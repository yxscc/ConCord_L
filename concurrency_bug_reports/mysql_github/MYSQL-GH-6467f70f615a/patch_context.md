# Patch Context: MYSQL-GH-6467f70f615a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6467f70f615a62508bab96538e277f33036f1d68

### Commit Message
```
[PATCH] BUG#36093405: Signal 11 seen in Gtid_set::~Gtid_set

Group Replication maintains a memory structure that keeps track of
transactions accepted to commit but not committed on all members
yet. This structure, named certification info, is used to detect
conflicts and dependencies between transactions.
The certification info is cleaned periodically and on Group
Replication stop.
There was a race identified between these two operations, more
precisely:
 1) Certifier::garbage_collect()
    -> while (it != certification_info.end()) {
         if (it->second->is_subset_not_equals(stable_gtid_set)) {
           if (it->second->unlink() == 0) delete it->second;
 2) Certifier::~Certifier()
    -> clear_certification_info();
       -> for (Certification_info::iterator it = certification_info.begin();
              it != certification_info.end(); ++it) {
            if (it->second->unlink() == 0) delete it->second;

`clear_certification_info()` was being called without securing
exclusive access to `certification_info` which could cause
concurrent access to its items, more precisely `delete it->second`.

To solve the above issue, `~Certifier()` (like all other callers) do
secure the exclusive access to certification info.

Change-Id: I28111d41adb54248d90137ee9d2c17196de045e8
---
 plugin/group_replication/include/certifier.h |  3 +-
 plugin/group_replication/src/certifier.cc    | 58 +++++++++++++++++++-
 2 files changed, 59 insertions(+), 2 deletions(-)
```

### File: `plugin/group_replication/include/certifier.h`

**Changed lines:**
```diff
+#include <atomic>
-  bool initialized;
+  std::atomic<bool> initialized{false};
```

### File: `plugin/group_replication/src/certifier.cc`

**Changed lines:**
```diff
+  mysql_mutex_lock(&LOCK_certification_info);
+  initialized = false;
-  delete broadcast_thread;
+  mysql_mutex_unlock(&LOCK_certification_info);
+  delete broadcast_thread;
+  mysql_mutex_assert_owner(&LOCK_certification_info);
+  if (!is_initialized()) {
+    return 1;
+  }
+
+
+  if (!is_initialized()) {
+    return 1;
+  }
+
+  if (!is_initialized()) {
+    return 1;
+  }
+
+
+  if (!is_initialized()) {
+    return;
+  }
+
+
+  if (!is_initialized()) {
+    return;
+  }
+
+
+  if (!is_initialized()) {
+    return;
+  }
+
+  if (!is_initialized()) {
+    return {-1, -1};
+  }
+
+  if (!is_initialized()) {
+    return 1;
+  }
+
+  if (!is_initialized()) {
+    return;
+  }
+
+  if (!is_initialized()) {
+    return;
+  }
+
... (truncated)
```
