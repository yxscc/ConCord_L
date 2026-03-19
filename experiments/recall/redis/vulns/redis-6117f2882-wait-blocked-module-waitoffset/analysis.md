## Summary

Redis Modules API 的“阻塞模块命令”与复制一致性机制 `WAIT` 存在 **时序/可见性缺陷**：客户端在模块命令里被 block/unblock 的路径会更新 `c->woff`（WAIT 用来判断复制进度的 offset），导致 `WAIT` **提前返回**，从而让“看似已传播”的写入其实还未传播到 replica。

## Fix commit

- **Commit**：`6117f2882286e972d934fd652b69433528f46e3f`（PR `#12220`）
- **Title**：Fix WAIT for clients being blocked in a module command
- **Files**：`src/module.c` + 模块测试与 tcl 用例

## Root cause（根因）

`WAIT` 的语义依赖每个 client 的 `c->woff`（wait offset）来判断“需要等待的复制进度”。但模块命令的 blocked/unblocked 流程会改写 `c->woff`，使得 `WAIT` 在某些 blocked client 场景下 **认为已经满足 offset 条件**，从而不等待真实的传播完成。

## Fix（修复思路）

在 `moduleHandleBlockedClients` 解除阻塞（`unblockClient(c, ...)`）后，直接把 `c->woff` 更新为 `server.master_repl_offset`，保守地假设“模块命令可能发生了传播”，从而让 `WAIT` 不会因为旧值/错误更新而提前返回。

## Concurrency aspect（并发语义点）

这类 bug 的核心不是“多线程数据竞争”，而是 **异步阻塞/恢复** 与 **复制传播** 两个执行流之间的 **时序一致性**：

- 一个执行流：模块命令把 client 阻塞、稍后恢复并继续执行/返回结果
- 另一个执行流：复制机制在后台推进 offset 并驱动 `WAIT` 的判定

因此它适合用 ConCord 的 DSL 表达成“block/unblock 发生后，WAIT 的可见性/顺序约束必须成立”这一类规则（偏 *asynchronous ordering*）。

