# Patch Context: MYSQL-GH-88e355165191

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/88e355165191ae1e4e2b89285529fe3ace32f3d5

### Commit Message
```
[PATCH] BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING
 LOCK_OFFLINE_MODE.

Concurrent execution of the following statements:
SET GLOBAL offline_mode=ON;
SHOW VARIABLES LIKE 'offline_mode';
may result in a server deadlock.
This happens because there is one thread of execution that acquires the locks
LOCK_thd_data, LOCK_global_system_variables , LOCK_offline_mode whereas
the other thread acquires LOCK_global_system_variables, LOCK_offline_mode
and LOCK_thd_data. This incompatible different order of acquisition of locks
results in a deadlock.

The patch fixes this by removing the lock LOCK_offline_mode thereby making
the global variable offline_mode atomic. LOCK_global_system_variables
should not be held when non-super connections are terminated.
---
 mysql-test/r/server_offline_1.result | 17 +++++++++++++++++
 mysql-test/t/server_offline_1.test   | 21 +++++++++++++++++++++
 sql/auth/sql_authentication.cc       |  6 +-----
 sql/mysqld.cc                        |  9 ++-------
 sql/mysqld.h                         | 17 +++++++++++++++--
 sql/sys_vars.cc                      | 14 ++++++++++----
 6 files changed, 66 insertions(+), 18 deletions(-)
```

### File: `mysql-test/r/server_offline_1.result`

**Changed lines:**
```diff
+#
+#  BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.
+#
+connect con1, localhost, root,,;
+SET DEBUG_SYNC='after_lock_offline_mode_acquire SIGNAL lock_offline_mode_acquired WAIT_FOR lock_thd_data_acquired';
+SET GLOBAL offline_mode=ON;;
+connection default;
+SET DEBUG_SYNC='now WAIT_FOR lock_offline_mode_acquired';
+SET DEBUG_SYNC='materialize_session_variable_array_THD_locked SIGNAL lock_thd_data_acquired';
+SHOW VARIABLES LIKE 'offline_mode';;
+connection con1;
+# reaping execution status for SET GLOBAL offline_mode=ON;
+connection default;
+Variable_name	Value
+offline_mode	ON
+disconnect con1;
+SET DEBUG_SYNC='RESET';
```

### File: `mysql-test/t/server_offline_1.test`

**Changed lines:**
```diff
+--echo #
+--echo #  BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.
+--echo #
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
```

### File: `sql/auth/sql_authentication.cc`

**Changed lines:**
```diff
-      mysql_mutex_lock(&LOCK_offline_mode);
-      bool tmp_offline_mode = offline_mode;
-      mysql_mutex_unlock(&LOCK_offline_mode);
-
-      if (tmp_offline_mode) {
+      if (mysqld_offline_mode()) {
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-static PSI_mutex_key key_LOCK_offline_mode;
-bool offline_mode = 0;
+std::atomic<bool> offline_mode;
-mysql_mutex_t LOCK_offline_mode;
-  mysql_mutex_destroy(&LOCK_offline_mode);
-  mysql_mutex_init(key_LOCK_offline_mode, &LOCK_offline_mode,
-                   MY_MUTEX_INIT_FAST);
+  set_mysqld_offline_mode(false);
-  { &key_LOCK_offline_mode, "LOCK_offline_mode", PSI_FLAG_SINGLETON, 0, PSI_DOCUMENT_ME},
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-extern bool offline_mode;
+extern std::atomic<bool> offline_mode;
-extern mysql_mutex_t LOCK_offline_mode;
+/**
+  Get mysqld offline mode.
+
+  @return a bool indicating the offline mode status of the server.
+*/
+inline bool mysqld_offline_mode() { return offline_mode.load(); }
+
+/**
+  Set offline mode with a given value
+
+  @param value true or false indicating the offline mode status of server.
+*/
+inline void set_mysqld_offline_mode(bool value) { offline_mode.store(value); }
+
```

### File: `sql/sys_vars.cc`

**Changed lines:**
```diff
-  if (offline_mode == true) killall_non_super_threads(thd);
+  DEBUG_SYNC(thd, "after_lock_offline_mode_acquire");
+
+  if (mysqld_offline_mode()) {
+    // Unlock the global system varaible lock as kill holds LOCK_thd_data.
+    mysql_mutex_unlock(&LOCK_global_system_variables);
+    killall_non_super_threads(thd);
+    mysql_mutex_lock(&LOCK_global_system_variables);
+  }
+
-static PolyLock_mutex PLock_offline_mode(&LOCK_offline_mode);
-                                     &PLock_offline_mode, NOT_IN_BINLOG,
-                                     ON_CHECK(0),
+                                     NO_MUTEX_GUARD, NOT_IN_BINLOG, ON_CHECK(0),
```
