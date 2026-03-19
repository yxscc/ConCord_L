## Summary

在 Redis 脚本执行期间发生 **yielding long command** 时，若有 `allow-busy`
命令进入 `processCommand`，旧逻辑可能触发 `handleClientsBlockedOnKeys()`，
从而在脚本仍未完成时唤醒被阻塞客户端，破坏脚本原子性，并导致断言触发。

## Fix commit

- **Commit**：`8226f39fb200a6a2d6f57d027ffc55319fb85d92`
- **Title**：do not call handleClientsBlockedOnKeys inside yielding command
- **Files**：`src/server.c`

## Root cause（根因）

`processCommand` 在调用 `call(c, flags)` 后，若 `server.ready_keys` 非空，
会直接调用 `handleClientsBlockedOnKeys()` 唤醒阻塞客户端。  
当当前线程处于 **yielding long command**（如忙碌脚本）时，该唤醒破坏了
脚本执行的原子性，并触发断言问题。

## Fix（修复思路）

在调用 `handleClientsBlockedOnKeys()` 前增加条件：
仅当 **不在 yielding long command** 时才允许唤醒被阻塞客户端：

```c
if (listLength(server.ready_keys) && !isInsideYieldingLongCommand())
    handleClientsBlockedOnKeys();
```

## Concurrency / atomicity aspect

该问题本质是 **并发/原子性约束**：脚本执行的“原子区”中不应处理
被阻塞客户端的唤醒逻辑。

