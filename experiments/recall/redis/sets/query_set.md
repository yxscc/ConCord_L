## Redis 查询集（Query Set / Spec Set）

本文件列出召回率实验的 **查询/规范集合**：这些 spec/query 应当来源于“非测试集”的其它漏洞修复案例。

### 约定

- 每个 query/spec 对应一个或多个漏洞条目（`../vulns/<VULN_ID>/analysis.md`）。
- 进入 query set 的最低要求：
  - 能基于修复信息抽象出可复用的同步拓扑/约束；
  - 用该 spec/query 能检测出其“来源漏洞”（self-detect）。

### 查询集条目（2）

- **Q1: shutdown unblock context safety**
  - **VULN_ID**：`redis-fae5b1a19-shutdown-unblock-reset-crash`
  - **修复 commit**：`fae5b1a19d0972c2f4274004f15be3d2f90c856c`（PR `#10440`）
  - **漏洞版本**：`fae5b1a19^`
  - **Spec**：`../specs/q3_context_safety.concord`
  - **说明文档**：`../vulns/redis-fae5b1a19-shutdown-unblock-reset-crash/analysis.md`
  - **自检**：通过（`blocked.c` 上发现 3 处违反）

- **Q2: inbound cluster link use-after-free**
  - **VULN_ID**：`redis-6c03786b6-inbound-cluster-link-uaf`
  - **修复 commit**：`6c03786b66d27a53629cac21d5b89b17bfad6b65`（PR `#11255`）
  - **漏洞版本**：`6c03786b6^`
  - **Spec**：`../specs/t2_cluster_link_uaf.concord`
  - **说明文档**：`../vulns/redis-6c03786b6-inbound-cluster-link-uaf/analysis.md`
  - **自检**：通过（`cluster.c` 上 2 处违反，位于 `setClusterNodeToInboundClusterLink()`）

### 候选（待扩充）

- `redis-aa139e2f0-client-unblock-crash`：需要能表达 “可选 callback 调用守卫” 的 spec
- `redis-e4eb18b30-module-client-change-crash`：更偏状态一致性，不易用拓扑 DSL 表达

