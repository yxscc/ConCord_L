## Summary

Celix 在注销 service factory 的路径上存在 **use-after-free** 风险：
service tracker 在移除 tracked entry 时，对服务实例的 unget/销毁顺序与
useCount 同步不一致，可能在仍有并发使用者时释放对象。

## Fix commit

- **Commit**：`905188635df2f8e0cca20fb63490f2a676bde48a`
- **Title**：Resolve use-after-free when unregister service factory
- **Files**：`libs/framework/src/service_tracker.c`

## Root cause（根因）

`serviceTracker_untrackTracked` 在移除服务时，先执行回调与引用释放，
再等待 `useCount` 归零并销毁 tracked。若服务 factory 注销与并发访问交错，
可能在 `useCount` 未稳定时释放 tracked/服务实例，导致 UAF。

## Fix（修复思路）

修复调整了生命周期顺序与同步点：

- 在 `serviceTracker_untrackTracked` 中 **先等待** `useCount` 降至安全阈值；
- 将 `bundleContext_ungetService` 移出回调流程，改为在 untrack 阶段统一处理；
- 明确 `useCount` 约束（`assert(tracked->useCount == 1)`）后销毁 tracked。

## Evidence（修复证据）

补丁移除了 `tracked_waitAndDestroy`，并在 untrack 中引入等待逻辑与
明确的销毁顺序，将 `ungetService` 从 `serviceTracker_invokeRemovingService`
移到 `serviceTracker_untrackTracked`。

## 适合集合归类建议

- **Query Set 候选**：适合（服务注销与并发使用的生命周期同步问题）。

