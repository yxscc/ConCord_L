# Patch Context: MYSQL-GH-c9fba2a83920

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c9fba2a83920b1d64926736b3e228b97ef0d6bb0

### Commit Message
```
[PATCH] Bug#36841094 concurrent access to Logging::Registry does not
 scale

Concurrent logging is doesn't scale as access through the
Logging::Registry is protected with a std::lock_guard which limits read
and write access to 1.

Change
======

- use a std::shared_mutex instead of a std::mutex to allow concurrent
  read and exclusive write access.

Change-Id: Ieb70ed9c6c1d386dca344ad4c70f53ed2beb6006
---
 .../include/mysql/harness/logging/registry.h  |  6 ++--
 router/src/harness/src/logging/registry.cc    | 31 +++++++++++--------
 2 files changed, 21 insertions(+), 16 deletions(-)
```

### File: `router/src/harness/include/mysql/harness/logging/registry.h`

**Changed lines:**
```diff
-#include <mutex>
+#include <shared_mutex>
-  void flush_all_loggers(const std::string dst = "");
+  void flush_all_loggers(const std::string &dst = "");
-  mutable std::mutex mtx_;
+  mutable std::shared_mutex mtx_;
```

### File: `router/src/harness/src/logging/registry.cc`

**Changed lines:**
```diff
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::unique_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::unique_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::unique_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
+
+
-void Registry::flush_all_loggers(const std::string dst) {
-  std::lock_guard<std::mutex> lock(mtx_);
+void Registry::flush_all_loggers(const std::string &dst) {
+  std::unique_lock lock(mtx_);
+
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::unique_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::unique_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
+
+
-  std::lock_guard<std::mutex> lock(mtx_);
+  std::shared_lock lock(mtx_);
```
