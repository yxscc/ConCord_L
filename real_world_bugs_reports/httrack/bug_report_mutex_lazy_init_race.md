# HTTrack：`hts_mutexlock` 的 lazy-init 竞态导致“锁失效”（并发进入临界区）

## 结论（你可以直接放进论文动机/案例）

HTTrack 的互斥锁封装 `hts_mutexlock()` 采用 **“第一次使用时初始化（lazy init）”** 的方式：

- **`if (*mutex == NULL) hts_mutexinit(mutex);`**

但这个初始化过程没有任何原子性/全局保护，导致 **多个线程可以同时为同一个逻辑锁各自创建不同的 `pthread_mutex_t` 实例**。在这种情况下，不同线程可能分别锁住不同的底层互斥量，从而出现：

- **多个线程同时进入本应互斥的临界区（锁失效）**  
- 进而对“受该锁保护的共享状态”产生 **数据竞争、状态破坏、内存破坏**（取决于临界区内容）

这属于典型的 **状态门控/同步语义被破坏（Locking semantics violation）**，比单纯崩溃更“tricky”，也更贴合你 DSL 里的“状态/顺序语义”贡献点。

## 受影响代码（源码位置）

- **lazy init 逻辑**：`targets/httrack/src/htsthread.c` 中 `hts_mutexlock()`
- **真实使用点（示例）**：`targets/httrack/src/htsweb.c` 中 `static htsmutex pingMutex = HTSMUTEX_INIT;`
  - `client_ping()` 线程会周期性调用 `getPingId()`（加锁 `pingMutex`）
  - 服务器主线程每次 `accept()` 后调用 `pingHandler()`（同样加锁 `pingMutex`）
  - 两线程并发首次访问 `pingMutex` 时，存在触发窗口

### 关键代码片段（引用）

`hts_mutexlock()` 的 lazy-init 逻辑如下（注意：没有任何全局锁/原子 CAS 来保证初始化唯一性）：

```193:205:targets/httrack/src/htsthread.c
HTSEXT_API void hts_mutexlock(htsmutex * mutex) {
  assertf(mutex != NULL);
  if (*mutex == HTSMUTEX_INIT) {        /* must be initialized */
    hts_mutexinit(mutex);
  }
  assertf(*mutex != NULL);
#ifdef _WIN32
  assertf((*mutex)->handle != NULL);
  WaitForSingleObject((*mutex)->handle, INFINITE);
#else
  pthread_mutex_lock(&(*mutex)->handle);
#endif
}
```

## 影响（Impact）

- **并发正确性**：互斥锁不再提供互斥保证，导致共享状态“看似受锁保护但实际上可并发访问”
- **安全性（可能）**：若临界区保护的是指针生命周期、引用计数、链表/哈希表结构等，可能演化为：
  - Use-After-Free / double-free
  - 内存破坏（heap corruption）
  - 逻辑绕过（状态门控失效）

> 注：这里不强行把它包装成“远程可利用 RCE”，更容易被社区接受；更合适的定位是 **并发同步缺陷导致的潜在内存破坏**。

## 根因（Root Cause）

### 关键问题

`hts_mutexlock()` 在检测到 `*mutex == HTSMUTEX_INIT` 时会调用 `hts_mutexinit()` 分配并初始化一个新的 mutex 对象，然后把指针写回 `*mutex`。

如果两个线程同时执行：

1. 两者都观察到 `*mutex == NULL`
2. 两者都分别分配/初始化各自的 mutex 对象
3. 不同线程在随后的 `pthread_mutex_lock(&(*mutex)->handle)` 处，**可能锁住不同底层互斥量**

结果就是：**锁的“唯一性”被破坏**，互斥语义不成立。

## 复现（PoC）

我提供一个“提取自 HTTrack 逻辑”的独立 PoC，用来稳定证明 **同一逻辑锁在并发 lazy-init 下会失效**（表现为临界区并发进入）。

- PoC 文件：`bug_reports/httrack/poc_mutex_lazy_init_race.c`

### 编译

```bash
gcc -O2 -pthread /home/ConCord/bug_reports/httrack/poc_mutex_lazy_init_race.c -o /tmp/httrack_mutex_race_poc
```

### 运行

```bash
/tmp/httrack_mutex_race_poc
```

期望现象（满足其一即可证明问题）：

- 输出 **`violations > 0`**（临界区并发进入）
- 或者在 glibc/pthreads 的调试断言开启时直接 **触发 `pthread_mutex_lock` 断言失败/abort**（我在该环境下观测到这一种）

## 修复建议（Patch 思路）

核心是保证 “lazy init 的唯一性”：

- **方案 A（最稳）**：禁止 lazy init，要求显式 `hts_mutexinit()`（并在所有使用点确保初始化）
- **方案 B（折中）**：在 `hts_mutexlock()` 内为初始化路径加一个全局初始化锁（或 `pthread_once` / 原子 CAS）
  - 伪代码：
    - `if (*mutex == NULL) { lock(global_init_lock); if (*mutex == NULL) init(); unlock(global_init_lock); }`

## 你论文里怎么写更“容易被接受”

- 把它作为 **“同步原语封装缺陷 → 破坏上层状态门控”** 的真实例子
- 强调它不是“威胁模型乱打”，而是 **库内部并发语义不成立**，会让后续所有“以为受锁保护”的状态机变得不可信


