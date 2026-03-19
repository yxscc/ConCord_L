# Patch Context: MYSQL-GH-39fcd0c3731e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/39fcd0c3731e995389b9f5db9b768e5a8d834233

### Commit Message
```
[PATCH] Bug#38201771: Invalid lock usage in connection_control
 component

Fix non-functional mutex locking code in connection_control
component (within Failed_attempts_list_imp class).

Change-Id: Ie8e833dc2c501ca7fdd9876c831644b6a6884bfd
---
 .../connection_control/connection_control_pfs_table.cc | 10 +++++-----
 .../connection_control/failed_attempts_list_imp.h      |  3 +--
 2 files changed, 6 insertions(+), 7 deletions(-)
```

### File: `components/connection_control/connection_control_pfs_table.cc`

**Changed lines:**
```diff
-  std::unique_lock<std::mutex> const LOCK_failed_attempts_list;
+  const std::unique_lock<std::shared_mutex> lock(mutex_);
-  std::unique_lock<std::mutex> const LOCK_failed_attempts_list;
+  const std::unique_lock<std::shared_mutex> lock(mutex_);
-  std::unique_lock<std::mutex> const LOCK_failed_attempts_list;
+  const std::unique_lock<std::shared_mutex> lock(mutex_);
-  std::shared_lock<std::shared_mutex> const LOCK_shared_failed_attempts_list;
+  const std::shared_lock<std::shared_mutex> lock(mutex_);
-  std::shared_lock<std::shared_mutex> const LOCK_shared_failed_attempts_list;
+  const std::shared_lock<std::shared_mutex> lock(mutex_);
```

### File: `components/connection_control/failed_attempts_list_imp.h`

**Changed lines:**
```diff
-  std::mutex LOCK_failed_attempts_list;
-  std::shared_mutex LOCK_shared_failed_attempts_list;
+  std::shared_mutex mutex_;
```
