## Summary

Celix 在移除 tracked service 时存在 **useCount 竞态**：
等待/移除顺序不正确可能导致并发使用者与移除逻辑交错，
出现 useCount 同步失序，进而引发错误释放或不一致状态。

## Fix commit

- **Commit**：`b04b1bac6c6706e09a5716b502fb74db7fac4f30`
- **Title**：Resolve tracked service useCount race when removing service
- **Files**：`libs/framework/src/service_tracker.c`

## Root cause（根因）

旧逻辑在 `serviceTracker_untrackTracked` 中 **先等待** `useCount`，
再执行 `serviceTracker_invokeRemovingService`。该回调可能改变服务使用状态，
导致等待条件与实际使用交错，形成竞态窗口。

## Fix（修复思路）

将等待逻辑移动到回调与集合移除之后：

- 先执行移除回调与集合更新；
- 然后等待 `useCount` 降到安全值；
- 再进行后续 unget/销毁步骤。

## Evidence（修复证据）

补丁将 `useCount` 等待块从函数开头移动到 `serviceTracker_invokeRemovingService`
及集合移除之后。

## 适合集合归类建议

- **Query Set 候选**：适合（典型并发移除与引用计数同步的竞态问题）。

