# Module GT vs Pattern Deep Dive

Last updated: 2026-03-20

本文档用于替代 `EVALUATION_PROGRESS.md` 的模块级深入分析，按模块逐个给出：

1. 数据集 ground truth bug 清单  
2. 代表性 bug 深入分析（需要什么 pattern、现有 pattern 为什么检不出）  
3. 结论归因：`缺少 pattern` / `有 pattern 但漏检` / `非并发噪声`  
4. 下一步优化策略（Top 3）

---

## 1) `drivers/usb/misc` (8 bugs, 最小优先)

### 1.1 Ground Truth Bugs

- `SYZBOT-d1fedb1c1fdb07fc` - KASAN: use-after-free Read in usb_free_coherent
- `SYZBOT-0243cb250a51eeef` - KASAN: use-after-free Read in adu_disconnect
- `SYZBOT-c3c1820847d4446b` - KMSAN: use-after-free in adu_disconnect
- `SYZBOT-6d8505fcdf25f00a` - KASAN: use-after-free Read in chaoskey_disconnect
- `SYZBOT-cfe6d93e0abab9a0` - KASAN: use-after-free Read in iowarrior_disconnect
- `SYZBOT-b29250c3325abff0` - KMSAN: use-after-free in mutex_spin_on_owner
- `SYZBOT-a4021767a0770756` - KMSAN: use-after-free in iowarrior_disconnect
- `SYZBOT-422188bce66e7602` - KASAN: slab-use-after-free Read in chaoskey_disconnect

### 1.2 检测现状

- Findings: `20`
- 模式分布：`NestedMutexMissingSubclass(12)` / `LockUnlockAfterDestroy(5)` / `LockContainerFreeBeforeUnlock(3)`
- 结论：当前命中的模式几乎都在做“锁嵌套/锁内释放顺序”检查，而该模块 GT 的主问题是 **disconnect/open/release 生命周期竞态 UAF**，语义不对齐。

### 1.3 深入 bug 分析（代表）

#### Bug A: `SYZBOT-c3c1820847d4446b` (`adutux.c`)

- patch message 明确指出根因：disconnect 提前清空 `dev->udev`（当作“断开标记”），而 release 并发看到该标记后可提前 free，导致 disconnect 后续访问 UAF。
- 需要的 pattern（建议）：
  - `DisconnectPoisonVsReleaseFree`
  - 语义：当 `disconnect` 路径写入“poison/disconnected flag”（如 `dev->udev = NULL`）后，若尚未完成 `deregister/teardown`，并发 `release` 路径可能把对象释放。
- 现有 pattern 为什么检不出：
  - `NestedMutexMissingSubclass` 只看锁层级，不建模 **状态位写入 -> 生命周期终结 -> 并发 release** 的时序。
  - `LockUnlockAfterDestroy` 关注“先 destroy 再解锁”类反模式，也不表达“标记过早导致并发 free”。

##### 深入时序复盘（执行记录 #1）

- **修复提交**：`44efc269db7929f6275a1fa927ef082e533ecde0`（`USB: adutux: fix use-after-free on disconnect`）
- **关键改动**：将 `dev->udev = NULL`（poison/disconnect 标记）从 `usb_deregister_dev()` 前移动到后面，并置于合适互斥区间。
- **竞态路径**
  - 路径 A（disconnect）：
    1. 进入 `adu_disconnect()`
    2. 若过早执行 `dev->udev = NULL`
    3. 但 `disconnect` 尚未完成 `usb_deregister_dev` / teardown
  - 路径 B（release/open）：
    1. 并发回调读取 `dev->udev == NULL`
    2. 误判设备已完全断开，提前 `adu_delete(dev)` 或走释放路径
    3. 路径 A 后续仍访问 `dev`，触发 UAF
- **根因本质**：`disconnect-state publish` 与 `lifetime finalization` 非原子，导致“状态先可见、生命周期未完成”。

##### Pattern 需求（可检测语义）

- 目标模式名：`DisconnectPoisonVsReleaseFree`
- 最小必要条件：
  1. 在 `disconnect` 路径写入 disconnect/poison 状态（如 `dev->udev = NULL` 或 `present = 0`）
  2. 在并发 `release/open` 路径将该状态作为“可释放/不可用”判据
  3. poison 写入到真正 teardown 完成之间存在窗口（无同一锁保护）
- 降误报约束：
  - 仅在同一对象 `dev` 上建模；
  - 必须存在 `usb_deregister_dev` / `*_delete` / `kfree` 生命周期终结事件；
  - 至少一侧路径出现 unlock/跨函数返回导致可并发窗口。

##### DSL 草案（初版）

```text
pattern DisconnectPoisonVsReleaseFree {
  event PoisonFlag {
    function_matches: ["*disconnect*"]
    statement_matches: ["*->udev = NULL*", "*->present = 0*"]
  }
  event Deregister {
    call_matches: ["usb_deregister_dev"]
  }
  event FreeObj {
    call_matches: ["*delete*", "kfree"]
  }
  event ReleasePathCheck {
    function_matches: ["*release*", "*open*"]
    statement_matches: ["if*->udev*", "if*->present*"]
  }

  where:
    happens_before(PoisonFlag, Deregister) &&
    is_concurrent(ReleasePathCheck, PoisonFlag) &&
    reaches(ReleasePathCheck, FreeObj)
}
```

##### 为什么现有 pattern 失效（精确结论）

- 不是“调参可解”的问题，而是**语义缺口**：
  - 现有命中模式只表达锁嵌套或锁内释放顺序；
  - 不表达“状态发布顺序是否早于生命周期完成”的并发契约。

#### Bug B: `SYZBOT-422188bce66e7602` (`chaoskey.c`)

- patch message：`open()` 原来只在锁下做 `open++`，未在同一原子区检查设备是否仍 `present`；导致和 `disconnect()` 竞争时，open 可能在设备已移除后仍成功，后续 UAF。
- 需要的 pattern（建议）：
  - `OpenAfterRemoveRace`
  - 语义：`open` 成功条件（present/device-alive）与引用计数递增必须在同一锁保护区内，避免 TOCTOU。
- 现有 pattern 为什么检不出：
  - 当前命中的三个 pattern没有“**成功返回条件与状态检查原子性**”语义，无法抓到 open/remove 竞态。

##### 深入时序复盘（执行记录 #2）

- **修复提交**：`422dc0a4d12d0b80dd3aab3fe5943f665ba8f041`（`USB: chaoskey: fail open after removal`）
- **关键改动**：
  - 新增全局互斥：`chaoskey_list_lock`
  - `open()` 在同一临界区内执行：`present` 检查 + `open++`
  - `disconnect/release` 路径也纳入同一全局互斥协调
- **竞态路径**
  - 路径 A（open）：
    1. 找到 `dev` 后，旧代码只在锁下 `++dev->open`
    2. 但不保证 `present` 检查与 `open++` 原子一致
  - 路径 B（disconnect）：
    1. 读取 `open==0`，走资源释放
    2. A/B 交错时可能出现“open 成功返回，但设备已在 disconnect 后释放”
- **根因本质**：`open success condition` 与 `liveness check` 不在同一互斥语义域，形成 TOCTOU。

##### Pattern 需求（可检测语义）

- 目标模式名：`OpenAfterRemoveRace`
- 最小必要条件：
  1. `open` 路径对 `dev->open`/引用计数做递增；
  2. `disconnect` 路径可将对象标记为非 present 并释放；
  3. `present` 判断与 `open++` 不在同一锁保护区（或跨不同锁域）。
- 降误报约束：
  - 只在 `open/release/disconnect` 经典三元函数族触发；
  - 需存在设备可见性字段（`present`、`udev`、`intfdata`）；
  - 要求有一条路径可达 `free/delete`。

##### DSL 草案（初版）

```text
pattern OpenAfterRemoveRace {
  event OpenInc {
    function_matches: ["*open*"]
    statement_matches: ["*->open++*", "++*->open"]
  }
  event PresenceCheck {
    function_matches: ["*open*"]
    statement_matches: ["if*->present*", "if*->udev*"]
  }
  event DisconnectMark {
    function_matches: ["*disconnect*"]
    statement_matches: ["*->present = 0*", "*->udev = NULL*"]
  }
  event FreeOnDisconnect {
    function_matches: ["*disconnect*", "*release*"]
    call_matches: ["*free*", "*delete*"]
  }

  where:
    is_concurrent(OpenInc, DisconnectMark) &&
    reaches(DisconnectMark, FreeOnDisconnect) &&
    not_guarded_by_same_lock(PresenceCheck, OpenInc)
}
```

##### 为什么现有 pattern 失效（精确结论）

- 现有 `LockUnlockAfterDestroy`/`LockContainerFreeBeforeUnlock` 仅覆盖“销毁与锁顺序”；
- 该 bug 的关键是 **“成功返回条件原子性”**，属于状态一致性竞态，不是简单锁序问题。

### 1.4 模块归因

- **缺少 pattern（主因）**
  - `DisconnectPoisonVsReleaseFree`
  - `OpenAfterRemoveRace`
  - `RefAcquireBeforePublish`（部分 bug 涉及 interface/dev 引用次序）
- **有 pattern但漏检（次因）**
  - 暂无强证据；目前更像是 pattern 语义本身不覆盖。
- **非并发噪声**
  - 少量 bug 由 fuzz patch 触发/放大，需在评估中单独标记来源，避免影响 pattern recall 判断。

#### Bug C: `SYZBOT-cfe6d93e0abab9a0` (`iowarrior.c`)

- patch message：`USB: iowarrior: fix use-after-free on disconnect`。
- 核心点：此前为修 deadlock 调整过锁区间，意外把 `dev->present=0` 放到不安全窗口；`release()` 可在 disconnect 尚未完成时先释放对象。
- 需要的 pattern（建议）：
  - `StateFlagCheckOutsideLock`
  - 语义：设备状态标记（`present/opened`）读写不在同一锁域，且状态被用于决定 delete/free 路径。
- 现有 pattern 为什么检不出：
  - 现有模式不会比较“**状态字段读写锁域一致性**”；
  - 也不会要求“状态字段参与对象生命周期决策”这一语义。

##### 深入时序复盘（执行记录 #3）

- **修复提交**：`edc4746f253d907d048de680a621e121517f484b`
- **关键改动**（在 `iowarrior_disconnect`）：
  - 把 `dev->present = 0` 移到 `mutex_lock(&dev->mutex)` 保护区内；
  - 在 `opened` 分支与非 `opened` 分支都显式 `mutex_unlock(&dev->mutex)`，避免释放窗口异常。
- **竞态路径**
  - 路径 A（disconnect）：
    1. `usb_set_intfdata(interface, NULL)` 后若未在 `dev->mutex` 内及时更新 `present`
    2. 继续走 opened 判定与清理分支
  - 路径 B（release/read/write）：
    1. 并发读取旧状态（`present/opened`）
    2. 提前进入 delete/free 或继续访问旧对象
  - 结果：A/B 路径在对象生命周期边界处交错，造成 UAF。

##### Pattern 需求（可检测语义）

- 目标模式名：`StateFlagCheckOutsideLock`
- 最小必要条件：
  1. 同一状态字段（如 `dev->present`）在多个并发路径上读写；
  2. 至少一条访问未受对象主锁（如 `dev->mutex`）保护；
  3. 该字段被用于驱动生命周期动作（`delete/free/wakeup/kill_urb`）。
- 降误报约束：
  - 仅在字段名命中 `present|opened|disconnected|dead`；
  - 仅在同对象 `dev` 上；
  - 需观测到后续生命周期 API（`*_delete`, `kfree`, `usb_kill_urb`）。

##### DSL 草案（初版）

```text
pattern StateFlagCheckOutsideLock {
  event FlagWrite {
    statement_matches: ["*->present = *", "*->opened = *"]
  }
  event FlagReadBranch {
    statement_matches: ["if (*->present*)", "if (*->opened*)"]
  }
  event ObjMainLock {
    statement_matches: ["mutex_lock(&*->mutex)"]
  }
  event LifeEnd {
    call_matches: ["*delete*", "kfree", "usb_kill_urb"]
  }

  where:
    accesses_same_field(FlagWrite, FlagReadBranch) &&
    is_concurrent(FlagWrite, FlagReadBranch) &&
    not_guarded_by(FlagReadBranch, ObjMainLock) &&
    reaches(FlagReadBranch, LifeEnd)
}
```

### 1.5 优先优化项（Top 3）

1. 新增 `DisconnectPoisonVsReleaseFree`（USB misc 子系统优先）。
2. 新增 `OpenAfterRemoveRace`，强制“状态检查 + open/ref++”同锁原子性。
3. 在 USB 子系统事件库中补充 `disconnect/open/release` 语义事件，避免仅靠通用锁模式。

---

## 2) `net/l2tp` (14 bugs)

### 2.1 Ground Truth Bugs

- `SYZBOT-065d0fc357520c8f` - KASAN: use-after-free Read in l2tp_session_create
- `SYZBOT-fbeeb5c3b538e854` - KASAN: use-after-free Read in pppol2tp_connect (3)
- `SYZBOT-ea6a3225be87d722` - KASAN: use-after-free Read in ip6_hold_safe
- `SYZBOT-9824322d106666c1` - KASAN: use-after-free Write in ip6_hold_safe
- `SYZBOT-141a2e866b6ed8c8` - possible deadlock in sk_common_release
- `SYZBOT-1665a0a4a1d6d4d3` - possible deadlock in __inet_inherit_port
- `SYZBOT-f545f7c3545aae6d` - possible deadlock in dccp_v4_ctl_send_reset
- `SYZBOT-de987172bb74a381` - possible deadlock in l2tp_tunnel_register
- `SYZBOT-6c501cc339ace71c` - possible deadlock in l2tp_tunnel_register (2)
- `SYZBOT-20bcdb10c89a4706` - possible deadlock in inet_put_port
- `SYZBOT-bbd35b345c7cab0d` - possible deadlock in release_sock
- `SYZBOT-c041b4ce3a6dfd1e` - KASAN: slab-use-after-free Write in l2tp_session_delete
- `SYZBOT-b471b7c936301a59` - KASAN: slab-use-after-free Read in l2tp_tunnel_del_work
- `SYZBOT-7312e82745f7fa25` - KCSAN: data-race in l2tp_tunnel_del_work / sk_common_release (7)

### 2.2 检测现状

- Findings: `0`
- 结论：这是“**事件抽取/模式入口完全失配**”而非单一 pattern 精度问题。

### 2.3 深入 bug 分析（代表）

#### Bug A: `SYZBOT-065d0fc357520c8f`

- patch主题：`l2tp: fix races in tunnel creation`。
- 根因聚焦：对象在完全建立/持有正确引用前被发布到可并发访问结构，后续路径可见后触发 UAF。
- 需要的 pattern：
  - `RegisterBeforeRefcount` / `PublishBeforeInit`（l2tp 版本）
- 现有 pattern检不出原因：
  - 当前规则偏向 timer/workqueue/RCU/通用锁序，不覆盖“注册发布-引用计数-可见性”组合约束。

#### Bug B: `SYZBOT-ea6a3225be87d722`

- patch主题：`use sk_dst_check() to avoid race on sk->sk_dst_cache`。
- 根因：缓存指针访问与并发更新竞争，典型 stale pointer。
- 需要的 pattern：
  - `StaleCachedPointerRace`（针对 `sk_dst_cache` 这类缓存字段）
- 现有 pattern检不出原因：
  - 无“缓存字段有效性检查 API（如 sk_dst_check）缺失”语义。

### 2.4 模块归因

- **缺少 pattern（主因）**：`RegisterBeforeRefcount`、`StaleCachedPointerRace`、`WorkItemVsSockReleaseRace`
- **有 pattern但漏检**：暂无证据（0 findings）。
- **非并发噪声**：部分 deadlock 标题跨子系统调用链较长，需单独做可检测性标注。

### 2.5 优先优化项（Top 3）

1. 为 L2TP 添加 `tunnel/session register/publish/refcount` 事件。
2. 新增 `StaleCachedPointerRace`（首个目标字段 `sk->sk_dst_cache`）。
3. 增加 `workqueue(del_work)` 与 `sk_common_release` 并发模板。

---

## 3) `net/sctp` (18 bugs)

### 3.1 Ground Truth Bugs

- `SYZBOT-0f775f734aa841af` - INFO: rcu detected stall in save_stack_trace
- `SYZBOT-deec965c578bb9b8` - INFO: rcu detected stall in kmem_cache_alloc_node_trace
- `SYZBOT-93c2b62ec4215f45` - INFO: rcu detected stall in __save_stack_trace
- `SYZBOT-fe62a0c9aa6a85c6` - KASAN: use-after-free Read in sctp_transport_get_next
- `SYZBOT-c7dd55d7aec49d48` - KASAN: use-after-free Read in sctp_id2assoc
- `SYZBOT-56a40ceee5fb3593` - KASAN: use-after-free Read in sctp_outq_select_transport
- `SYZBOT-0b05d8aa7cb18510` - KASAN: use-after-free Read in sctp_hash_transport
- `SYZBOT-aad231d51b192315` - KASAN: use-after-free Read in sctp_epaddr_lookup_transport
- `SYZBOT-7823fa3f3e2d6934` - KASAN: use-after-free Read in sctp_outq_tail
- `SYZBOT-e3b35fe7918ff0ee` - KCSAN: data-race in sctp_assoc_migrate / sctp_hash_obj
- `SYZBOT-cbb289816e728f56` - KASAN: use-after-free Read in sctp_auth_free
- `SYZBOT-5be8aebb1b7dfa90` - KASAN: use-after-free Read in decode_session6
- `SYZBOT-bbe538efd1046586` - KASAN: use-after-free Read in sctp_do_8_2_transport_strike
- `SYZBOT-b774577370208727` - KASAN: use-after-free Write in sctp_auth_shkey_hold
- `SYZBOT-9276d76e83e3bcde` - KASAN: use-after-free Read in __lock_sock
- `SYZBOT-a236dd8e9622ed89` - KASAN: use-after-free Write in sctp_auth_shkey_hold (2)
- `SYZBOT-f781ae43b7b8c3ab` - KCSAN: data-race in sctp_poll / sctp_wfree (3)
- `SYZBOT-c59e6bb54e762049` - possible deadlock in ipv6_sock_mc_close (4)

### 3.2 深入 bug 分析（代表）

#### Bug: `SYZBOT-e3b35fe7918ff0ee`

- 语义：`sctp_assoc_migrate` 与 hash/lookup 路径对同一共享字段并发读写。
- 需要的 pattern：
  - `ConcurrentFieldAccessRace`（结构体字段级读写竞态）
- 为什么现有 pattern检不出：
  - 本轮 sctp findings 主要是 `Timer*`、`RCU*`、`BHContextPlainUnlock`、`LockContainerFreeBeforeUnlock`，对字段级 R/W race 无表达能力。

### 3.3 模块归因

- **缺少 pattern（主因）**：字段级数据竞争模式不足。
- **有 pattern但漏检（次因）**：少量 UAF 可能可映射到现有生命周期模式，但证据不足（LLM 高置信覆盖低）。
- **证据不足声明**：该模块当前大部分 bug 在分析结果里为低置信，需要后续基于 patch 做人工二次标注。

### 3.4 优先优化项（Top 3）

1. 新增 `ConcurrentFieldAccessRace`（读写同字段，锁域不一致）。
2. 对 `assoc/transport` 对象建立显式生命周期事件。
3. 将低置信 bug 做 patch-based 人工归类，再回填 pattern 需求。

---

## 4) `net/xfrm` (18 bugs)

### 4.1 Ground Truth Bugs

- `SYZBOT-9aba39977d8f64b9` - KASAN: use-after-free Read in xfrm_policy_inexact_insert
- `SYZBOT-87da0517ca1d154f` - KASAN: use-after-free Read in xfrm_policy_lookup_bytype
- `SYZBOT-efd77299e1e802fe` - KASAN: use-after-free Read in xfrm_migrate
- `SYZBOT-ae4bda7fbf4ae4fb` - KASAN: use-after-free Read in __xfrm_policy_bysel_ctx
- `SYZBOT-5c4fda922a0a685e` - KASAN: use-after-free Read in xfrm_policy_insert_list
- `SYZBOT-0025447b4cb6f208` - KASAN: use-after-free Write in __xfrm_policy_unlink (2)
- `SYZBOT-59752237f7ab21c3` - WARNING: suspicious RCU usage in xfrm_alloc_userspi
- `SYZBOT-2792672c6a63f1dc` - WARNING: suspicious RCU usage in xfrm_get_sadinfo
- `SYZBOT-670c11fba80a72c5` - WARNING: suspicious RCU usage in xfrm_get_policy
- `SYZBOT-bfb3cbc2e9467b56` - WARNING: suspicious RCU usage in xfrm_get_spdinfo
- `SYZBOT-0165480d4ef07360` - KASAN: use-after-free Write in xfrm_hash_rebuild
- `SYZBOT-3d9866419b4aa8f9` - WARNING: suspicious RCU usage in xfrm_set_default
- `SYZBOT-3b6f9218b1301ddd` - possible deadlock in dquot_commit
- `SYZBOT-5f8dcabe4a3b2c51` - KASAN: use-after-free Read in ntfs_attr_find
- `SYZBOT-77ad9b041885397c` - KCSAN: data-race in xfrmi_xmit / xfrmi_xmit (3)
- `SYZBOT-0e4bddc579aeb72e` - KCSAN: data-race in xfrm_sk_policy_insert / xfrm_sk_policy_insert (3)
- `SYZBOT-453b4249be2d6230` - KCSAN: data-race in xfrm_lookup_with_ifid / xfrm_lookup_with_ifid (7)
- `SYZBOT-a25ee9d20d31e483` - KASAN: slab-use-after-free Write in __xfrm_state_delete

### 4.2 深入 bug 分析（代表）

#### Bug: `SYZBOT-59752237f7ab21c3` (`xfrm_alloc_userspi`)

- 语义：RCU 保护对象访问缺少正确 dereference/annotation 或锁上下文。
- 需要的 pattern：
  - `RCUPointerWithoutDereference`
  - `RCUPointerMissingAnnotation`
- 现有 pattern为何漏检：
  - 虽然已有 `RCUTraverseWithoutLock` / `RCUAccessorWithoutLock`，但更偏“遍历路径缺锁”；此处核心是 pointer annotation + API 使用契约，语义粒度不同。

### 4.3 模块归因

- **缺少 pattern**：`RCUPointerWithoutDereference`、`RCUPointerMissingAnnotation`。
- **有 pattern但漏检**：存在（LLM 标记 `pattern_exists_but_missed` 的 RCU 类 bug）。
- **非并发噪声**：存在明显非并发逻辑 bug（如 policy merge infinite loop），评估时应剔除或单列。

### 4.4 优先优化项（Top 3）

1. 增加 RCU pointer contract 检查（annotation + dereference API）。
2. 细分 `RCUTraverseWithoutLock` 与 `RCUPointerContract` 两类告警。
3. 在评估指标中新增“并发可检测性分层”，剔除非并发噪声。

---

## 5) `net/tipc` (24 bugs)

### 5.1 Ground Truth Bugs

- `SYZBOT-aae58876fb5a1fad` - KASAN: use-after-free Read in tipc_group_size
- `SYZBOT-b743957adcee51f5` - WARNING: suspicious RCU usage in tipc_bearer_find
- `SYZBOT-749d9d87c294c00c` - BUG: sleeping function called from invalid context at net/core/sock.c:LINE (3)
- `SYZBOT-aa245f26d42b8305` - KASAN: use-after-free Read in tipc_sub_unsubscribe (2)
- `SYZBOT-d64b64afc5566010` - KASAN: use-after-free Read in tipc_nametbl_stop
- `SYZBOT-b9c8f3ab2994b7cd` - KASAN: use-after-free Read in tipc_group_fill_sock_diag
- `SYZBOT-48804b87c16588ad` - KASAN: use-after-free Read in sock_i_ino
- `SYZBOT-79de6f09efc55fec` - suspicious RCU usage at ./include/net/inet_sock.h:LINE
- `SYZBOT-eae585ba2cc2752d` - KASAN: use-after-free Read in kfree_skb (2)
- `SYZBOT-10a9db47c3a0e13e` - KASAN: use-after-free Read in tipc_group_bc_cong
- `SYZBOT-99f20222fc5018d2` - KASAN: use-after-free Read in tipc_mcast_xmit
- `SYZBOT-e863893591cc7a62` - KASAN: use-after-free Read in tipc_sk_filter_rcv
- `SYZBOT-c4c4b2bb358bb936` - KASAN: use-after-free Read in rt_cache_valid
- `SYZBOT-d2a8670576fa63d1` - KASAN: use-after-free Read in tipc_nl_node_dump_monitor_peer
- `SYZBOT-dbe02e13bcce52bc` - KASAN: use-after-free Read in tipc_udp_nl_dump_remoteip
- `SYZBOT-47bbc6b678d317cc` - WARNING: suspicious RCU usage in tipc_l2_send_msg
- `SYZBOT-6ea1f7a8df64596e` - KASAN: use-after-free Read in tipc_bcast_get_mode
- `SYZBOT-e9cc557752ab126c` - KASAN: use-after-free Read in tipc_named_reinit
- `SYZBOT-d5aa7e0385f6a5d0` - possible deadlock in cleanup_net
- `SYZBOT-e96a7ba46281824c` - KASAN: use-after-free Read in tipc_mcast_xmit (2)
- `SYZBOT-e6741b97d5552f97` - KASAN: use-after-free Read in tipc_recvmsg
- `SYZBOT-73a4f2b28371d552` - BUG: sleeping function called from invalid context in tipc_crypto_start
- `SYZBOT-47af19f3307fc9c5` - KASAN: use-after-free Read in tipc_named_reinit (2)
- `SYZBOT-d7dad7fd4b392110` - KASAN: slab-use-after-free Read in tipc_mon_reinit_self

### 5.2 深入 bug 分析（代表）

#### Bug A: `SYZBOT-aae58876fb5a1fad` (`tipc_group_size`)

- patch语义：`poll()` 读取 group 指针，与 `setsockopt(join/leave)` 并发释放竞争。
- 需要的 pattern：`SocketPollVsSetsockoptRace`。
- 现有 pattern为何不行：当前命中集中在 `Timer*` + `RCUTraverseWithoutLock`，与 `poll/setsockopt` 双 syscall 竞争模型不匹配。

#### Bug B: `SYZBOT-b743957adcee51f5` (`tipc_nl_compat_link_set`)

- patch语义：调用 `tipc_bearer_find/tipc_media_find` 前未持 `RTNL`。
- 需要的 pattern：`MissingRTNLLockOnCall`（callee 契约驱动）。
- 现有 pattern为何漏检：有 `RTNLDeadlock`/`RCU*` 模式，但入口在 `node/bearer`，未覆盖 `netlink_compat` 这条路径。

### 5.3 模块归因

- **缺少 pattern**：`SocketPollVsSetsockoptRace`、`StalePointerAcrossCondWait`
- **有 pattern但漏检**：RCU/RTNL 类模式存在，但入口与调用链覆盖不完整
- **噪声**：部分 bug 偏逻辑错误（非并发主因）

### 5.4 优先优化项（Top 3）

1. 增补 `tipc/socket.c` 与 `tipc/netlink_compat.c` 事件入口。
2. 增加 call-contract 类模式（调用前必须持锁）。
3. 新增“锁释放后复用旧指针”模板。

---

## 6) `sound/core` (27 bugs)

### 6.1 Ground Truth Bugs

（完整清单见 `module_eval_config.json` 中 `sound/core` 的 27 个 bug id）

### 6.2 深入 bug 分析（代表）

#### Bug A: `SYZBOT-dc09047bce382062` (`snd_ctl_elem_add`)

- patch语义：加锁范围不足，add/remove 复合操作被并发打断。
- 需要的 pattern：`InsufficientLockScope` / `RaceAddRemoveControl`
- 现有 pattern为何不行：现有 `LockUnlockAfterDestroy` 命中的是“锁内销毁顺序”，不是“复合操作锁范围不足”。

#### Bug B: `SYZBOT-d5136d4d3240cbe4` (`snd_seq_timer_interrupt`)

- patch语义：close 后可被 re-arm，回调访问已释放对象。
- 需要的 pattern：`TimerRearmedAfterStop`（带 DEAD 标志语义）。
- 现有 pattern为何漏检：`TimerCallbackVsFree` 已有，但命中点偏到 `seq_virmidi`，缺少 `timer.c` 目标函数约束。

### 6.3 模块归因

- **缺少 pattern（主因）**：锁范围不足、lookup-vs-delete、bitfield data race、sleep-in-invalid-context。
- **有 pattern但漏检（次因）**：timer 类模式在同子系统内位置漂移明显。

### 6.4 优先优化项（Top 3）

1. `sound/core/timer.c` 加强函数级约束（减少位置漂移）。
2. 新增 `InsufficientLockScope` 与 `UnprotectedFieldReadWrite`。
3. 增加 `lookup-returned pointer vs concurrent delete` 模板。

---

## 7) 总结：现阶段最有价值的模式缺口

1. **生命周期竞态类（USB/L2TP/TIPC）**  
   `DisconnectPoisonVsReleaseFree` / `OpenAfterRemoveRace` / `RegisterBeforeRefcount` / `StalePointerAcrossCondWait`
2. **字段级并发读写类（SCTP/SOUND）**  
   `ConcurrentFieldAccessRace` / `BitfieldDataRace` / `UnprotectedFieldReadWrite`
3. **RCU/锁契约类（XFRM/TIPC）**  
   `RCUPointerContract`（annotation+deref）/ `MissingRTNLLockOnCall`

---

## 8) 已实现的新 Pattern（2026-03-20）

### 8.1 新增 Spec 文件

| 文件 | Pattern 数 | 覆盖模块 |
|------|-----------|----------|
| `q24_usb_disconnect_lifecycle.concord` | 5 | drivers/usb/misc |
| `q25_tunnel_session_lifecycle.concord` | 6 | net/l2tp, net/tipc |
| `q26_socket_syscall_race.concord` | 6 | net/tipc, net/sctp |
| `q27_field_access_race.concord` | 6 | net/sctp |
| `q28_rcu_pointer_contract.concord` | 7 | net/xfrm |
| `q29_sound_subsystem_race.concord` | 8 | sound/core |

### 8.2 Pattern 清单

**q24 (USB Disconnect Lifecycle)**:
- `DisconnectPoisonVsReleaseFree`: disconnect 设置 poison flag 后 release 并发 free
- `OpenAfterRemoveRace`: open 的 present 检查与 open++ 不在同一锁域
- `StateFlagCheckOutsideLock`: 状态标记读写锁域不一致
- `USBInterfaceDataRace`: usb_set_intfdata/usb_get_intfdata 竞态
- `DisconnectVsIOOperationRace`: disconnect 与 IO 操作竞态

**q25 (Tunnel/Session Lifecycle)**:
- `RegisterBeforeRefcount`: 对象发布到全局结构前引用计数未初始化
- `WorkqueueVsSocketReleaseRace`: workqueue 回调与 socket release 竞态
- `StaleCachedPointerRace`: 缓存指针访问与更新并发
- `LockVariantMismatchBH`: 锁变体不匹配（BH context）
- `SleepUnderSpinlock`: spinlock 下睡眠
- `TunnelDestroyVsLookupRace`: tunnel 销毁与查找竞态

**q26 (Socket Syscall Race)**:
- `PollVsSetsockoptRace`: poll 与 setsockopt 竞态
- `MissingRTNLLockOnNetlink`: netlink handler 缺少 RTNL 锁
- `StalePointerAfterWait`: 条件等待后指针过期
- `TOCTOUAcrossLockRelease`: 锁释放跨越的 TOCTOU
- `GroupConnectionStateRace`: group/connection 状态竞态
- `MulticastSendRace`: 多播发送竞态

**q27 (Field Access Race)**:
- `ConcurrentFieldAccessRace`: 并发字段读写竞态
- `IteratorWithoutRefHold`: 迭代器未持有引用
- `LockScopeTooNarrow`: 锁范围过窄
- `MissingMemoryOrderingAnnotation`: 缺少内存序注解
- `HashRehashRace`: hash/rehash 竞态
- `AssociationLifecycleRace`: association 生命周期竞态

**q28 (RCU Pointer Contract)**:
- `RCUPointerWithoutDereference`: RCU 指针未使用 rcu_dereference
- `MissingNullCheckAfterRCUDeref`: rcu_dereference 后缺少 NULL 检查
- `NonAtomicStatsIncrement`: 非原子统计计数器增量
- `RCUReadSectionMissing`: 缺少 RCU 读区间
- `XFRMPolicyStateLookupRace`: XFRM policy/state 查找竞态
- `NetnsTeardownRace`: netns 销毁竞态
- `XFRMHashRebuildRace`: XFRM hash 重建竞态

**q29 (Sound Subsystem Race)**:
- `InsufficientLockScope`: 复合操作锁范围不足
- `TimerRearmedAfterStop`: timer stop 后被重新 arm
- `CallbackVsCloseRace`: 回调执行与 close 竞态
- `LookupAccessAfterUnlock`: 查找返回指针后解锁访问
- `ListOperationWithoutLock`: 链表操作无锁
- `ControlElementAddRemoveRace`: 控制元素添加/删除竞态
- `SeqPortSubscriptionRace`: sequencer port 订阅竞态
- `PCMStreamOpenCloseRace`: PCM 流 open/close 竞态

### 8.3 泛化性设计原则

1. **使用函数族通配符**：`*disconnect*`, `*release*`, `*_poll` 而非具体函数名
2. **使用字段命名模式**：`*->present`, `*->udev`, `*->disconnected` 匹配常见命名
3. **抽象语义而非实现**：描述并发契约（如"状态发布早于生命周期完成"）
4. **提供 guard 机制**：通过 guard 排除已知安全模式，降低误报

### 8.4 预期覆盖

| 模块 | 预期覆盖 bugs | 主要 Pattern |
|------|--------------|-------------|
| drivers/usb/misc | 6-8 / 8 | DisconnectPoisonVsReleaseFree, OpenAfterRemoveRace |
| net/l2tp | 8-10 / 14 | RegisterBeforeRefcount, StaleCachedPointerRace |
| net/tipc | 12-16 / 24 | PollVsSetsockoptRace, MissingRTNLLockOnNetlink |
| net/sctp | 10-14 / 18 | ConcurrentFieldAccessRace, IteratorWithoutRefHold |
| net/xfrm | 10-14 / 18 | RCUPointerWithoutDereference, NonAtomicStatsIncrement |
| sound/core | 15-20 / 27 | InsufficientLockScope, TimerRearmedAfterStop |

**总预期**：61-82 / 109 bugs (56%-75% Recall)
