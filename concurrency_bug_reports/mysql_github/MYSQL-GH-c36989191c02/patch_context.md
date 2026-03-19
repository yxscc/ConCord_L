# Patch Context: MYSQL-GH-c36989191c02

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c36989191c02adfb07cae9ecf738fa30f70eb21b

### Commit Message
```
[PATCH] Bug#36388277: pfs-t unit test fails when compiled with
 -DWITH_LOCK_ORDER=ON

With the source configured using -DWITH_LOCK_ORDER=ON,
some performance schema unit tests are failing:

[runtime_output_directory]$ ./pfs-t | grep "not ok"
not ok 88 - assigned key
not ok 92 - assigned key
not ok 94 - assigned key SX
not ok 300 - index 16
not ok 302 - index 17

The fix was to introduce unit test stub for psi_metric_v1 service
and its initialize/cleanup methods. This prevents additional
rwlocks to be created under unit test when -DWITH_LOCK_ORDER=OFF,
thus making the tests consistent regardless of the configuration.

Change-Id: Idba3426ab79875313a603209b07436791c274b03
---
 storage/perfschema/unittest/pfs-t.cc                 | 10 +++++-----
 storage/perfschema/unittest/stub_telemetry_metrics.h |  8 ++++++++
 2 files changed, 13 insertions(+), 5 deletions(-)
```

### File: `storage/perfschema/unittest/pfs-t.cc`

**Changed lines:**
```diff
-  ok(dummy_rwlock_key == 3, "assigned key");
+  ok(dummy_rwlock_key == 1, "assigned key");
-  ok(dummy_rwlock_key == 4, "assigned key");
+  ok(dummy_rwlock_key == 2, "assigned key");
-  ok(dummy_rwlock_key == 5, "assigned key SX");
+  ok(dummy_rwlock_key == 3, "assigned key SX");
-  ok(rwlock_class->m_event_name_index == 16, "index 16");
+  ok(rwlock_class->m_event_name_index == 14, "index 14");
-  ok(rwlock_class->m_event_name_index == 17, "index 17");
+  ok(rwlock_class->m_event_name_index == 15, "index 15");
```

### File: `storage/perfschema/unittest/stub_telemetry_metrics.h`

**Changed lines:**
```diff
+#include "storage/perfschema/pfs_metrics_service_imp.h"
+
+void initialize_mysql_server_metrics_instrument_service() {}
+void cleanup_mysql_server_metrics_instrument_service() {}
+
+SERVICE_TYPE(psi_metric_v1)
+SERVICE_IMPLEMENTATION(performance_schema, psi_metric_v1){
+    nullptr, nullptr, nullptr, nullptr, nullptr};
```
