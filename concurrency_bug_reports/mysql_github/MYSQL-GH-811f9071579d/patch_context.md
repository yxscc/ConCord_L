# Patch Context: MYSQL-GH-811f9071579d

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/811f9071579dfafbdf0b7fb8ed76640e3360dc4f

### Commit Message
```
[PATCH] Bug#28761869 - LOCK_ORDER: Deadlock involving
 lock_offline_mode.

Post-push fix - Fix tests failing under non-debug build.
---
 mysql-test/r/server_offline_1.result     | 17 --------------
 mysql-test/r/server_offline_debug.result | 15 +++++++++++++
 mysql-test/t/server_offline_1.test       | 22 -------------------
 mysql-test/t/server_offline_debug.test   | 28 ++++++++++++++++++++++++
 4 files changed, 43 insertions(+), 39 deletions(-)
 create mode 100644 mysql-test/r/server_offline_debug.result
 create mode 100644 mysql-test/t/server_offline_debug.test
```

### File: `mysql-test/r/server_offline_1.result`

**Changed lines:**
```diff
-#
-#  BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.
-#
-connect con1, localhost, root,,;
-SET DEBUG_SYNC='after_lock_offline_mode_acquire SIGNAL lock_offline_mode_acquired WAIT_FOR lock_thd_data_acquired';
-SET GLOBAL offline_mode=ON;;
-connection default;
-SET DEBUG_SYNC='now WAIT_FOR lock_offline_mode_acquired';
-SET DEBUG_SYNC='materialize_session_variable_array_THD_locked SIGNAL lock_thd_data_acquired';
-SHOW VARIABLES LIKE 'offline_mode';;
-connection con1;
-# reaping execution status for SET GLOBAL offline_mode=ON;
-connection default;
-Variable_name	Value
-offline_mode	ON
-disconnect con1;
-SET DEBUG_SYNC='RESET';
```

### File: `mysql-test/r/server_offline_debug.result`

**Changed lines:**
```diff
+#
+#  BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.
+#
+SET @global_saved_tmp =  @@global.offline_mode;
+SET DEBUG_SYNC='after_lock_offline_mode_acquire SIGNAL lock_offline_mode_acquired WAIT_FOR lock_thd_data_acquired';
+SET GLOBAL offline_mode=ON;;
+SET DEBUG_SYNC='now WAIT_FOR lock_offline_mode_acquired';
+SET DEBUG_SYNC='materialize_session_variable_array_THD_locked SIGNAL lock_thd_data_acquired';
+SHOW VARIABLES LIKE 'offline_mode';;
+# reaping execution status for SET GLOBAL offline_mode=ON;
+Variable_name	Value
+offline_mode	ON
+SET DEBUG_SYNC='RESET';
+# Restoring the original values.
+SET @@global.offline_mode = @global_saved_tmp;
```

### File: `mysql-test/t/server_offline_1.test`

**Changed lines:**
```diff
-
-connect(con1, localhost, root,,);
-SET DEBUG_SYNC='after_lock_offline_mode_acquire SIGNAL lock_offline_mode_acquired WAIT_FOR lock_thd_data_acquired';
-
-SET DEBUG_SYNC='now WAIT_FOR lock_offline_mode_acquired';
-SET DEBUG_SYNC='materialize_session_variable_array_THD_locked SIGNAL lock_thd_data_acquired';
-
-
-SET DEBUG_SYNC='RESET';
-
```

### File: `mysql-test/t/server_offline_debug.test`

**Changed lines:**
```diff
+--source include/not_threadpool.inc
+--source include/have_debug.inc
+
+--echo #
+--echo #  BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.
+--echo #
+# Save the global value to be used to restore the original value.
+SET @global_saved_tmp =  @@global.offline_mode;
+
+connect(con1, localhost, root,,);
+SET DEBUG_SYNC='after_lock_offline_mode_acquire SIGNAL lock_offline_mode_acquired WAIT_FOR lock_thd_data_acquired';
+--send SET GLOBAL offline_mode=ON;
+--connection default
+
+SET DEBUG_SYNC='now WAIT_FOR lock_offline_mode_acquired';
+SET DEBUG_SYNC='materialize_session_variable_array_THD_locked SIGNAL lock_thd_data_acquired';
+--send SHOW VARIABLES LIKE 'offline_mode';
+
+--connection con1
+--echo # reaping execution status for SET GLOBAL offline_mode=ON;
+--reap;
+--connection default
+--reap;
+--disconnect con1
+
+SET DEBUG_SYNC='RESET';
+--echo # Restoring the original values.
+SET @@global.offline_mode = @global_saved_tmp;
```
