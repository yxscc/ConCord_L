# Patch Context: MYSQL-GH-bca050b73f4d

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bca050b73f4d6ded15ecfb5cdc5a9be7b8ba0219

### Commit Message
```
[PATCH] Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

Additional patch, fix compile errors and data race in unit test.

sql_base.cc:3152
mdl_ticket may be used uninitialized in this function

several places:
row.st_row_connect_status::thread_id may be used uninitialized in this function

unittest/gunit/test_utils.cc
TSAN reported data race for static variable 'expected_error'

Change-Id: I20ff3d281ae1614858f28dfad107f58ff9268bde
---
 sql/sql_base.cc                                                | 2 +-
 .../table_replication_applier_status_by_coordinator.h          | 2 +-
 storage/perfschema/table_replication_connection_status.h       | 2 +-
 unittest/gunit/test_utils.cc                                   | 3 ++-
 4 files changed, 5 insertions(+), 4 deletions(-)
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
-  MDL_ticket *mdl_ticket;
+  MDL_ticket *mdl_ticket= nullptr;
```

### File: `storage/perfschema/table_replication_applier_status_by_coordinator.h`

**Changed lines:**
```diff
-  ulonglong thread_id;
+  ulonglong thread_id{0};
```

### File: `storage/perfschema/table_replication_connection_status.h`

**Changed lines:**
```diff
-  ulonglong thread_id;
+  ulonglong thread_id{0};
```

### File: `unittest/gunit/test_utils.cc`

**Changed lines:**
```diff
+#include <atomic>
-uint expected_error= 0;
+std::atomic<uint> expected_error{0};
```
