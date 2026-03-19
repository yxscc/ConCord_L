# Patch Context: MYSQL-GH-34dbb8ee5372

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/34dbb8ee5372af654d0e8e4205291bee90d954e5

### Commit Message
```
[PATCH] Bug#30133150 innodb_data_pending_fsyncs shows unreasonable
 values

Counter of pending tablespace flushes (fsyncs) provided for diagnostic
purposes was an unsynchronized global variable. Concurrent access from
multiple threads occasionally caused unsigned underflow. Fixed by
replacing with atomic variable.

Change-Id: Ic210da9b5f3fd8b60e09f1e4c5fdbc08baf44fa6
---
 storage/innobase/fil/fil0fil.cc    | 7 ++++---
 storage/innobase/include/fil0fil.h | 3 ++-
 storage/innobase/os/os0file.cc     | 4 ++--
 storage/innobase/srv/srv0srv.cc    | 9 ++++++++-
 4 files changed, 16 insertions(+), 7 deletions(-)
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
+#include <fil0fil.h>
-ulint fil_n_pending_tablespace_flushes = 0;
+std::atomic<std::uint64_t> fil_n_pending_tablespace_flushes = 0;
-        ++fil_n_pending_tablespace_flushes;
+        fil_n_pending_tablespace_flushes.fetch_add(1);
-        --fil_n_pending_tablespace_flushes;
+        fil_n_pending_tablespace_flushes.fetch_sub(1);
```

### File: `storage/innobase/include/fil0fil.h`

**Changed lines:**
```diff
+#include <cstdint>
-extern ulint fil_n_pending_tablespace_flushes;
+extern std::atomic<std::uint64_t> fil_n_pending_tablespace_flushes;
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
-          "buffer pool: " ULINTPF "\n" ULINTPF " OS file reads, " ULINTPF
+          "buffer pool: " UINT64PF "\n" ULINTPF " OS file reads, " ULINTPF
-          n_log_pending_flushes, fil_n_pending_tablespace_flushes,
+          n_log_pending_flushes, fil_n_pending_tablespace_flushes.load(),
```

### File: `storage/innobase/srv/srv0srv.cc`

**Changed lines:**
```diff
+#include <limits>
-      log_pending_flushes() + fil_n_pending_tablespace_flushes;
+      log_pending_flushes() + fil_n_pending_tablespace_flushes.load();
+
+  // Check against unsigned underflow in debug - values close to max value
+  // may be result of mismatched increment/decrement or data race; investigate
+  // on failure
+  ut_ad(export_vars.innodb_data_pending_fsyncs <=
+        std::numeric_limits<ulint>::max() - 1000);
```
