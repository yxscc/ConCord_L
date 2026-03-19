## Summary

Redis 在 shutdown 流程中引入了“等待 replica 追平 offset 的宽限期”，并通过新增 `BLOCKED_SHUTDOWN` 让多个 client 能并行调用 `SHUTDOWN`。这不是传统 CVE，但它是一个非常典型的 **并发语义样本**：同一时刻存在多个控制流（信号触发、命令触发、复制 ACK 追平、client pause/unpause、阻塞 client 的 unblock）需要正确编排，否则极易出现“状态机错乱/资源提前释放/上下文破坏”类缺陷。

> 你现有的 `redis-fae5b1a19`（BLOCKED_SHUTDOWN + unblock/reset）其实就是在这个语义背景下暴露出来的更“漏洞化”的实例。

## Fix commit

- **Commit**：`45a155bd0f1fda38fe132498a9441feac56cb45f`（PR `#9872`）
- **Title**：Wait for replicas when shutting down
- **Key changes**：
  - 新增 `BLOCKED_SHUTDOWN` 与 `replyToClientsBlockedOnShutdown`
  - shutdown 进入“等待 replicas”阶段时：发送 GETACK、pause 写、并在 `serverCron` 中推进/完成 shutdown
  - 把 client pause 改为“按 purpose 计数/聚合”，避免不同 pause 源互相干扰

## Concurrency aspect（并发语义点）

这是一个“中型工程里非常值钱”的并发样本，因为它同时具备：

- **多入口触发**：SIGTERM/SIGINT vs `SHUTDOWN` 命令
- **跨阶段推进**：`prepareForShutdown` 失败时进入“shutdown initiated”状态，由 `serverCron` 驱动后续完成
- **阻塞/恢复**：多个 client 被 `blockClient(..., BLOCKED_SHUTDOWN)` 挂起，后续可能被 error/abort 一并唤醒
- **复制一致性约束**：等待 replica ack offset 与 master offset 对齐

从 ConCord 的 DSL 角度，这类样本非常适合用来写“拓扑 + 顺序”的 spec（Fork/Join 不一定是线程，也可以是事件循环的阶段切换 + barrier/pause）。

