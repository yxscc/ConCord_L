# Patch Context: MYSQL-GH-0b3825f2426f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0b3825f2426f7ba019b62eb481fe1a8068fecd18

### Commit Message
```
[PATCH] Bug#25027185: TSAN: DATA RACE IN MY_TIMER_MICROSECONDS

Fix data race in my_timer_microseconds() - use std::atomic
for static variable modified by multiple threads.

Also add more suppressions needed to run main.alter_table.
---
 mysql-test/tsan.supp | 8 ++++++++
 mysys/my_rdtsc.cc    | 9 +++++----
 2 files changed, 13 insertions(+), 4 deletions(-)
```

### File: `mysql-test/tsan.supp`

**Changed lines:**
```diff
+race:pfs_end_statement_v1
+race:PFS_memory_stat::count_free
+race:PFS_memory_stat::full_aggregate_to
+race:PFS_statement_stat::aggregate
+race:PFS_status_stats::aggregate_from
+
+race:Protocol_classic::get_rw_status
+race:THD::get_command
```

### File: `mysys/my_rdtsc.cc`

**Changed lines:**
```diff
+#include <atomic>
-    static ulonglong last_value= 0;
+    static std::atomic<ulonglong> atomic_last_value { 0 };
-      last_value= (ulonglong) tv.tv_sec * 1000000 + (ulonglong) tv.tv_usec;
+      atomic_last_value= (ulonglong) tv.tv_sec * 1000000 + (ulonglong) tv.tv_usec;
-      last_value++;
+      atomic_last_value++;
-    return last_value;
+    return atomic_last_value;
```
