# Patch Context: MYSQL-GH-a6dd8b0687bc

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a6dd8b0687bc461cac99f6c40a3046dfb2c41151

### Commit Message
```
[PATCH] Bug#38044378	Router logger acquires lock too often

On every log call, a mutex was acquired to check if the logger
is initialized, even when logging is disabled.

Code was changed to check if logger is already initialized before
acquiring the lock. An additional check is done after the lock
is acquired to avoid double-initialization from races.

Change-Id: I18838e56e2726d18d1f7cc069000f0c08d7b52f4
---
 router/src/harness/include/mysql/harness/logging/logger.h | 2 ++
 router/src/harness/src/logging/logger.cc                  | 5 ++++-
 2 files changed, 6 insertions(+), 1 deletion(-)
```

### File: `router/src/harness/include/mysql/harness/logging/logger.h`

**Changed lines:**
```diff
+#include <atomic>
+  mutable std::atomic<bool> logger_ready_{false};
```

### File: `router/src/harness/src/logging/logger.cc`

**Changed lines:**
```diff
+  if (logger_ready_.load()) return true;
+
-  if (logger_) return true;
+  if (logger_ready_.load()) return true;
+  logger_ready_.store(true);
```
