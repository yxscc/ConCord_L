# Patch Context: MYSQL-GH-4b9807ce21a2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/4b9807ce21a2d497e12b0310dba6b482b72e3abc

### Commit Message
```
[PATCH] Bug#19656296 FIND_ALL_KEYS SPAMS SERVER ERROR LOG WITH
 DEADLOCK/LOCK WAIT ERRORS

The server error log gets littered with client-side error messages:
Deadlock found when trying to get lock; try restarting transaction

A deadlock or lock wait timeout is NOT an error,
but a normal occurrence in a transactional database.
---
 mysql-test/r/error_simulation.result | 10 ++++++++++
 mysql-test/t/error_simulation.test   | 15 +++++++++++++++
 sql/filesort.cc                      | 14 ++++++++++++--
 sql/handler.cc                       |  1 +
 4 files changed, 38 insertions(+), 2 deletions(-)
```

### File: `mysql-test/r/error_simulation.result`

**Changed lines:**
```diff
+#
+# Bug#19656296 FIND_ALL_KEYS SPAMS SERVER ERROR LOG WITH 
+# DEADLOCK/LOCK WAIT ERRORS
+#
+create table t1(a int) ;
+insert into t1 values(1),(2),(3);
+set debug='d,bug19656296';
+select * from t1 order by a;
+ERROR 40001: Deadlock found when trying to get lock; try restarting transaction
+drop table t1;
```

### File: `mysql-test/t/error_simulation.test`

**Changed lines:**
```diff
+
+--echo #
+--echo # Bug#19656296 FIND_ALL_KEYS SPAMS SERVER ERROR LOG WITH 
+--echo # DEADLOCK/LOCK WAIT ERRORS
+--echo #
+
+# filesort.cc
+create table t1(a int) ;
+insert into t1 values(1),(2),(3);
+
+# Do not mtr.add_suppression here, avoid "Deadlock found ..." messages in log.
+set debug='d,bug19656296';
+--error ER_LOCK_DEADLOCK
+select * from t1 order by a;
+drop table t1;
```

### File: `sql/filesort.cc`

**Changed lines:**
```diff
+      DBUG_EXECUTE_IF("bug19656296", DBUG_SET("+d,ha_rnd_next_deadlock"););
-    file->print_error(error,MYF(ME_ERROR | ME_WAITTANG)); // purecov: inspected
-    num_records= HA_POS_ERROR;                            // purecov: inspected
+    myf my_flags;
+    switch (error) {
+    case HA_ERR_LOCK_DEADLOCK:
+    case HA_ERR_LOCK_WAIT_TIMEOUT:
+      my_flags= MYF(0);
+      break;
+    default:
+      my_flags= MYF(ME_INFO);
+    }
+    file->print_error(error, my_flags);
+    num_records= HA_POS_ERROR;
```

### File: `sql/handler.cc`

**Changed lines:**
```diff
+  DBUG_EXECUTE_IF("ha_rnd_next_deadlock", return HA_ERR_LOCK_DEADLOCK;);
```
