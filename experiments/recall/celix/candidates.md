## Celix 候选修复提交（候选 Query 来源）

说明：
- 这些条目来自 commit message 关键词筛选（use-after-free / race / double free / crash）。
- 仅作为候选池；需进一步阅读 diff 并确认可用 spec 表达。

### 候选列表

- `e98a6ec` #647: Fix use-after-free in `celix_framework_scheduleEvent`
- `7c65bfc` #595: fix use-after-free caused by cancelled service tracker
- `9051886` Resolve use-after-free when unregister service factory
- `b04b1ba` Resolve tracked service useCount race when removing service
- `edf619a` #99: Fix double free
- `9a5602f` [CID 335557] Fix use-after-free in http_admin
- `3c13b38` Fix corner-case use-after-free

