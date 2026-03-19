## Summary

Redis 在 Modules API 的“blocked on keys”路径存在 **解除阻塞后的重处理（reprocess）状态机缺陷**：当模块以非“常规键就绪流程”（例如超时、模块主动 `UnblockClient`、`CLIENT UNBLOCK`）解除阻塞时，客户端可能仍带有 `CLIENT_PENDING_COMMAND`，导致命令被 **自动重处理并再次阻塞**，形成异常循环/错误行为。

## Fix commit

- **Commit**：`4988b92850f131393b2aaf049e63bfc92f908dc2`（PR `#11832`）
- **Title**：Fix an issue when module decides to unblock a client which is blocked on keys
- **Files**：`src/blocked.c`（核心修复）+ 测试用例

## Root cause（根因）

从 `#11012` 起，key-blocking 会给 client 设置 `CLIENT_PENDING_COMMAND`，用于“解除阻塞后重处理命令”。  
但 **模块** 的阻塞/恢复语义与普通命令不同：模块可能在 reply_callback 内主动 `RedisModule_UnblockClient(...)`，此时再依赖“重处理”会导致模块命令 **再次进入 block** 或触发不符合预期的控制流。

## Fix（修复思路）

在 `blockForKeys(...)` 中，当阻塞类型是 `BLOCKED_MODULE` 时 **不设置** `CLIENT_PENDING_COMMAND`，避免模块命令进入“自动重处理”路径；同时移除了一处“unblock 时清除 pending flag”的特殊分支，统一语义。

## Concurrency aspect（并发语义点）

该问题更像 **异步事件驱动/回调** 下的状态机竞态：

- unblock 的触发源可能来自 timeout / signal / 外部命令 / 模块内部回调
- 不同触发源对应不同的“恢复语义”，但共享了一套通用 blocked client 基础设施

从 DSL 的角度，它适合建模为：当 `RedisModule_UnblockClient` 在模块回调中触发时，后续不应发生“命令重处理 → 再次进入 block”的路径（缺少正确的 *ordering/guard*）。

