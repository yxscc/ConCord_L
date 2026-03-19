## Summary

Celix 在 `celix_framework_scheduleEvent` 中存在潜在 **use-after-free**：
函数在释放/降低 bundle entry 的引用计数后仍继续访问 `event`，
若调度线程与卸载/释放并发，可能在日志/注册时访问到已释放对象。

## Fix commit

- **Commit**：`e98a6ec0942bc4c0ee660f68191bd300993565c1`
- **Title**：Fix use-after-free in celix_framework_scheduleEvent
- **Files**：`libs/framework/src/framework.c`

## Root cause（根因）

`celix_framework_scheduleEvent` 在写入 dispatcher 队列之前，会降低
bundle entry 的 useCount。若此时 bundle 被并发释放，`event` 可能被清理。
随后再次调用 `celix_scheduledEvent_getId(event)` 会触发 UAF。

## Fix（修复思路）

在降低引用计数之前先缓存 event id：

- `long id = celix_scheduledEvent_getId(event);`
- 后续日志、入队、返回值都使用 `id`，避免对可能已释放的 `event` 解引用。

## Evidence（修复证据）

补丁只移动/缓存 `event` 的 id：
在 `celix_framework_bundleEntry_decreaseUseCount()` 之前取 id，并用该 id
替代后续所有 `celix_scheduledEvent_getId(event)` 调用。

## 适合集合归类建议

- **Query Set 候选**：适合（典型的调度线程/引用计数释放时序问题，具备并发语义）。

