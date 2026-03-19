# Patch Context: MYSQL-GH-2f5f288aed5e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2f5f288aed5e620b46b36f7950097813fc8a8a63

### Commit Message
```
[PATCH] BUG#33438903: lv.plugin_running_mutex should be refactored to
 a Checkable_rwlock

The mutex `lv.plugin_running_mutex` was introduced to control
concurrent access between:
 1) START GROUP_REPLICATION;
 2) STOP GROUP_REPLICATION;
 3) SET @@GLOBAL.group_replication_XXX on options that cannot be
    run concurrently with START and STOP GROUP_REPLICATION;
 4) member actions UDFs;
on which the access was exclusive, thence the reason to use a mutex.
Later on, it was used to control:
 5) SELECT on performance_schema.replication_group_member_stats
though this only needs to be exclusive with START and STOP
GROUP_REPLICATION.

This is causing `SET @@GLOBAL.group_replication_XXX` commands to
fail when they do execute concurrently with `SELECT on
performance_schema.replication_group_member_stats`, which is
incorrect.

To solve the above issue this mutex was refactored into a read/write
lock, on which we have:
 1) START GROUP_REPLICATION;
      acquires a write lock.
 2) STOP GROUP_REPLICATION;
      acquires a write lock.
 3) SET @@GLOBAL.group_replication_XXX on options that cannot be
    run concurrently with START and STOP GROUP_REPLICATION;
      tries to acquire a read lock, if not possible the command ends
      immediately.
 4) member actions UDFs;
      tries to acquire a read lock, if not possible the command ends
      immediately.
 5) SELECT on performance_schema.replication_group_member_stats
      acquires a read lock.

Additional testing was added to cover all SET
@@GLOBAL.group_replication_XXX options and member actions UDFs
running concurrently with START and STOP GROUP_REPLICATION;

RB: 27277
---
 ...r_change_member_actions_during_stop.result |  43 +++
 .../r/gr_change_option_during_pfs.result      |  41 +++
 .../r/gr_psi_keys_mysql.result                |   2 +-
 .../r/gr_psi_keys_xcom.result                 |   2 +-
 .../r/gr_set_option_during_start.result       |  20 +-
 .../r/gr_set_option_during_stop.result        | 238 ++++++++++++
 .../gr_change_
```

### File: `mysql-test/suite/group_replication/r/gr_change_member_actions_during_stop.result`

**Changed lines:**
```diff
+include/group_replication.inc
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the master info repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START SLAVE; see the 'START SLAVE Syntax' in the MySQL Manual for more information.
+[connection server1]
+############################################################
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    STOP GROUP_REPLICATION command
+#    after the plugin_running_lock is acquired.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+############################################################
+# 2. Asynchronously execute STOP GROUP_REPLICATION command.
+[connection server_1]
+STOP GROUP_REPLICATION;
+[connection server1]
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_plugin_gr_stop_after_holding_plugin_running_lock";
+SET @@GLOBAL.DEBUG='-d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+############################################################
+# 3. Try to change Group Replication member actions while a
+#    STOP GROUP_REPLICATION is ongoing, they must fail.
+[connection server1]
+SELECT group_replication_reset_member_actions();
+ERROR HY000: The function 'group_replication_reset_member_actions' failed. It cannot be called while START or STOP GROUP_REPLICATION is ongoing.
+SELECT group_replication_enable_member_action("mysql_disable_super_read_only_if_primary", "AFTER_PRIMARY_ELECTION");
+ERROR HY000: The function 'group_replication_enable_member_action' failed. It cannot be called while START or STOP GROUP_REPLICATION is ongoing.
+SELECT group_replication_disable_member_action("mysql_disable_super_read_only_if_primary", "AFTER_PRIMARY_ELECTION");
+ERROR HY000: The function 'group_replication_disable_member_action' failed. It cannot be called while START or STOP GROUP_REPLICATION is ongoing.
+include/assert.inc [The version of replication_group_member_actions must be 1]
+############################################################
+# 4. Resume the STOP GROUP_REPLICATION command.
+[connection server1]
+SET DEBUG_SYNC= "now SIGNAL signal.resume_plugin_gr_stop_after_holding_plugin_running_lock";
+[connection server_1]
+include/gr_wait_for_member_state.inc
+############################################################
+# 5. Clean up.
+[connection server1]
+SET DEBUG_SYNC= 'RESET';
+SET @@GLOBAL.read_only= 0;
+include/group_replication_end.inc
```

### File: `mysql-test/suite/group_replication/r/gr_change_option_during_pfs.result`

**Changed lines:**
```diff
+include/group_replication.inc
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the master info repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START SLAVE; see the 'START SLAVE Syntax' in the MySQL Manual for more information.
+[connection server1]
+############################################################
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    SELECT * FROM performance_schema.replication_group_member_stats
+#    after the plugin_running_lock is acquired.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,group_replication_get_group_member_stats_plugin_running_lock_acquired';
+############################################################
+# 2. Asynchronously execute a query on the table
+#    performance_schema.replication_group_member_stats
+[connection server_1]
+SELECT CHANNEL_NAME, COUNT_TRANSACTIONS_ROWS_VALIDATING, COUNT_TRANSACTIONS_REMOTE_APPLIED FROM performance_schema.replication_group_member_stats;
+[connection server1]
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_get_group_member_stats_plugin_running_lock_acquired";
+SET @@GLOBAL.DEBUG='-d,group_replication_get_group_member_stats_plugin_running_lock_acquired';
+############################################################
+# 3. Change a Group Replication option, it must succeed.
+[connection server1]
+SET @group_replication_member_weight_saved= @@GLOBAL.group_replication_member_weight;
+SET @@GLOBAL.group_replication_member_weight= 100;
+include/assert.inc [group_replication_member_weight is 100]
+############################################################
+# 4. Resume the query on the table
+#    performance_schema.replication_group_member_stats
+[connection server1]
+SET DEBUG_SYNC= "now SIGNAL signal.resume_get_group_member_stats_plugin_running_lock_acquired";
+[connection server_1]
+CHANNEL_NAME	COUNT_TRANSACTIONS_ROWS_VALIDATING	COUNT_TRANSACTIONS_REMOTE_APPLIED
+group_replication_applier	0	1
+############################################################
+# 5. Clean up.
+[connection server1]
+SET @@GLOBAL.group_replication_member_weight= @group_replication_member_weight_saved;
+SET DEBUG_SYNC= 'RESET';
+include/group_replication_end.inc
```

### File: `mysql-test/suite/group_replication/r/gr_psi_keys_mysql.result`

**Changed lines:**
```diff
-wait/synch/mutex/group_rpl/LOCK_plugin_running	YES	YES	singleton	0	NULL
+wait/synch/rwlock/group_rpl/RWLOCK_plugin_running	YES	YES	singleton	0	NULL
```

### File: `mysql-test/suite/group_replication/r/gr_psi_keys_xcom.result`

**Changed lines:**
```diff
-wait/synch/mutex/group_rpl/LOCK_plugin_running	YES	YES	singleton	0	NULL
+wait/synch/rwlock/group_rpl/RWLOCK_plugin_running	YES	YES	singleton	0	NULL
```

### File: `mysql-test/suite/group_replication/r/gr_set_option_during_start.result`

**Changed lines:**
```diff
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
-ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing, or another GROUP REPLICATION option is being set.
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
```

### File: `mysql-test/suite/group_replication/r/gr_set_option_during_stop.result`

**Changed lines:**
```diff
+include/group_replication.inc
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the master info repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START SLAVE; see the 'START SLAVE Syntax' in the MySQL Manual for more information.
+[connection server1]
+############################################################
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    STOP GROUP_REPLICATION command
+#    after the plugin_running_lock is acquired.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+############################################################
+# 2. Asynchronously execute STOP GROUP_REPLICATION command.
+[connection server_1]
+STOP GROUP_REPLICATION;
+[connection server1]
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_plugin_gr_stop_after_holding_plugin_running_lock";
+SET @@GLOBAL.DEBUG='-d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+############################################################
+# 3. Try to change Group Replication options that cannot be
+#    change while a STOP GROUP_REPLICATION is ongoing, they
+#    must fail.
+[connection server1]
+SET SESSION sql_log_bin = 0;
+CREATE TABLE gr_options_that_cannot_be_change (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(64) UNIQUE KEY);
+INSERT INTO gr_options_that_cannot_be_change (name)
+SELECT VARIABLE_NAME FROM performance_schema.global_variables
+WHERE VARIABLE_NAME LIKE 'group_replication_%'
+ AND VARIABLE_NAME != 'group_replication_allow_local_lower_version_join'
+ AND VARIABLE_NAME != 'group_replication_bootstrap_group'
+ AND VARIABLE_NAME != 'group_replication_communication_stack'
+ AND VARIABLE_NAME != 'group_replication_consistency'
+ AND VARIABLE_NAME != 'group_replication_exit_state_action'
+ AND VARIABLE_NAME NOT LIKE 'group_replication_flow_control_%'
+ AND VARIABLE_NAME != 'group_replication_group_seeds'
+ AND VARIABLE_NAME != 'group_replication_local_address'
+ AND VARIABLE_NAME != 'group_replication_poll_spin_loops'
+ AND VARIABLE_NAME != 'group_replication_ssl_mode'
+ AND VARIABLE_NAME != 'group_replication_start_on_boot'
+ AND VARIABLE_NAME != 'group_replication_tls_source'
+ AND VARIABLE_NAME != 'group_replication_transaction_size_limit'
+ ORDER BY VARIABLE_NAME;
+SET SESSION sql_log_bin = 1;
+SET @value= @@GLOBAL.group_replication_advertise_recovery_endpoints;
+SET @@GLOBAL.group_replication_advertise_recovery_endpoints= @value;
+ERROR HY000: This option cannot be set while START or STOP GROUP_REPLICATION is ongoing.
+SET @value= @@GLOBAL.group_replication_auto_increment_increment;
+SET @@GLOBAL.group_replication_auto_increment_increment= @value;
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_change_member_actions_during_stop.test`

**Changed lines:**
```diff
+################################################################################
+# This test verifies that parallel execution of STOP GROUP_REPLICATION and
+# Group Replication member actions change are handled properly by the server.
+#
+# Test:
+# 0. The test requires one server: M1
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    STOP GROUP_REPLICATION command
+#    after the plugin_running_lock is acquired.
+# 2. Asynchronously execute STOP GROUP_REPLICATION command.
+# 3. Try to change Group Replication member actions while a
+#    STOP GROUP_REPLICATION is ongoing, they must fail.
+# 4. Resume the STOP GROUP_REPLICATION command.
+# 5. Clean up.
+################################################################################
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+--source include/have_group_replication_plugin.inc
+--let $rpl_skip_group_replication_start= 1
+--source include/group_replication.inc
+
+
+--echo ############################################################
+--echo # 1. Bootstrap a group on server1.
+--echo #    Setup a debug point that will block a future
+--echo #    STOP GROUP_REPLICATION command
+--echo #    after the plugin_running_lock is acquired.
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+
+
+--echo ############################################################
+--echo # 2. Asynchronously execute STOP GROUP_REPLICATION command.
+--let $rpl_connection_name= server_1
+--source include/rpl_connection.inc
+--send STOP GROUP_REPLICATION
+
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_plugin_gr_stop_after_holding_plugin_running_lock";
+SET @@GLOBAL.DEBUG='-d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+
+
+--echo ############################################################
+--echo # 3. Try to change Group Replication member actions while a
+--echo #    STOP GROUP_REPLICATION is ongoing, they must fail.
+--let $rpl_connection_name= server1
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_change_option_during_pfs.test`

**Changed lines:**
```diff
+################################################################################
+# This test verifies that parallel execution of
+# SELECT * FROM performance_schema.replication_group_member_stats and
+# Group Replication options change are handled properly by the server.
+#
+# Test:
+# 0. The test requires one server: M1
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    SELECT * FROM performance_schema.replication_group_member_stats
+#    after the plugin_running_lock is acquired.
+# 2. Asynchronously execute a query on the table
+#    performance_schema.replication_group_member_stats
+# 3. Change a Group Replication option, it must succeed.
+# 4. Resume the query on the table
+#    performance_schema.replication_group_member_stats
+# 5. Clean up.
+################################################################################
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+--source include/have_group_replication_plugin.inc
+--let $rpl_skip_group_replication_start= 1
+--source include/group_replication.inc
+
+
+--echo ############################################################
+--echo # 1. Bootstrap a group on server1.
+--echo #    Setup a debug point that will block a future
+--echo #    SELECT * FROM performance_schema.replication_group_member_stats
+--echo #    after the plugin_running_lock is acquired.
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,group_replication_get_group_member_stats_plugin_running_lock_acquired';
+
+
+--echo ############################################################
+--echo # 2. Asynchronously execute a query on the table
+--echo #    performance_schema.replication_group_member_stats
+--let $rpl_connection_name= server_1
+--source include/rpl_connection.inc
+--send SELECT CHANNEL_NAME, COUNT_TRANSACTIONS_ROWS_VALIDATING, COUNT_TRANSACTIONS_REMOTE_APPLIED FROM performance_schema.replication_group_member_stats
+
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_get_group_member_stats_plugin_running_lock_acquired";
+SET @@GLOBAL.DEBUG='-d,group_replication_get_group_member_stats_plugin_running_lock_acquired';
+
+
+--echo ############################################################
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_set_option_during_stop.test`

**Changed lines:**
```diff
+################################################################################
+# This test verifies that parallel execution of STOP GROUP_REPLICATION and
+# Group Replication options change are handled properly by the server.
+#
+# Test:
+# 0. The test requires one server: M1
+# 1. Bootstrap a group on server1.
+#    Setup a debug point that will block a future
+#    STOP GROUP_REPLICATION command
+#    after the plugin_running_lock is acquired.
+# 2. Asynchronously execute STOP GROUP_REPLICATION command.
+# 3. Try to change Group Replication options that cannot be
+#    change while a STOP GROUP_REPLICATION is ongoing, they
+#    must fail.
+# 4. Change Group Replication options that can be
+#    change while a STOP GROUP_REPLICATION is ongoing.
+# 5. Validate that we did test all Group Replication options.
+# 6. Resume the STOP GROUP_REPLICATION command.
+# 7. Clean up.
+################################################################################
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+--source include/have_group_replication_plugin.inc
+--let $rpl_skip_group_replication_start= 1
+--source include/group_replication.inc
+
+
+--echo ############################################################
+--echo # 1. Bootstrap a group on server1.
+--echo #    Setup a debug point that will block a future
+--echo #    STOP GROUP_REPLICATION command
+--echo #    after the plugin_running_lock is acquired.
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+SET @@GLOBAL.DEBUG='+d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+
+
+--echo ############################################################
+--echo # 2. Asynchronously execute STOP GROUP_REPLICATION command.
+--let $rpl_connection_name= server_1
+--source include/rpl_connection.inc
+--send STOP GROUP_REPLICATION
+
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+SET DEBUG_SYNC= "now WAIT_FOR signal.reached_plugin_gr_stop_after_holding_plugin_running_lock";
+SET @@GLOBAL.DEBUG='-d,gr_plugin_gr_stop_after_holding_plugin_running_lock';
+
+
... (truncated)
```

### File: `plugin/group_replication/include/plugin.h`

**Changed lines:**
```diff
-mysql_mutex_t *get_plugin_running_lock();
-Plugin_waitlock *get_plugin_online_lock();
+Checkable_rwlock *get_plugin_running_lock();
```

### File: `plugin/group_replication/include/plugin_psi.h`

**Changed lines:**
```diff
-    key_GR_LOCK_plugin_running,
+    key_GR_RWLOCK_plugin_running,
```

### File: `plugin/group_replication/include/plugin_variables.h`

**Changed lines:**
```diff
-  mysql_mutex_t plugin_running_mutex;
+  Checkable_rwlock *plugin_running_lock;
+    plugin_running_lock = nullptr;
```

### File: `plugin/group_replication/src/delayed_plugin_initialization.cc`

**Changed lines:**
```diff
-    MUTEX_LOCK(lock, get_plugin_running_lock());
+    Checkable_rwlock::Guard g(*get_plugin_running_lock(),
+                              Checkable_rwlock::WRITE_LOCK);
```

### File: `plugin/group_replication/src/plugin.cc`

**Changed lines:**
```diff
-mysql_mutex_t *get_plugin_running_lock() { return &lv.plugin_running_mutex; }
+Checkable_rwlock *get_plugin_running_lock() { return lv.plugin_running_lock; }
-  MUTEX_LOCK(lock, &lv.plugin_running_mutex);
+  Checkable_rwlock::Guard g(*lv.plugin_running_lock,
+                            Checkable_rwlock::WRITE_LOCK);
+  lv.plugin_running_lock->assert_some_wrlock();
-  MUTEX_LOCK(lock, &lv.plugin_running_mutex);
-  DBUG_EXECUTE_IF("gr_plugin_gr_stop_after_holding_plugin_running_mutex", {
+  Checkable_rwlock::Guard g(*lv.plugin_running_lock,
+                            Checkable_rwlock::WRITE_LOCK);
+  DBUG_EXECUTE_IF("gr_plugin_gr_stop_after_holding_plugin_running_lock", {
-        "signal.reached_plugin_gr_stop_after_holding_plugin_running_mutex "
+        "signal.reached_plugin_gr_stop_after_holding_plugin_running_lock "
-        "signal.resume_plugin_gr_stop_after_holding_plugin_running_mutex";
+        "signal.resume_plugin_gr_stop_after_holding_plugin_running_lock";
-  mysql_mutex_init(key_GR_LOCK_plugin_running, &lv.plugin_running_mutex,
-                   MY_MUTEX_INIT_FAST);
+  lv.plugin_running_lock = new Checkable_rwlock(
+#ifdef HAVE_PSI_INTERFACE
+      key_GR_RWLOCK_plugin_running
+#endif /* HAVE_PSI_INTERFACE */
+  );
-  mysql_mutex_destroy(&lv.plugin_running_mutex);
+  delete lv.plugin_running_lock;
+  lv.plugin_running_lock = nullptr;
-  This function tries to lock the plugin_running_mutex mutex.
-  It must only be used by check and update options functions.
-
-  If it succeeds to lock it, 0 is returned and the function caller
-  must release the mutex when done.
-  If the mutex is already locked, 1 is returned and the error
-  ER_UNABLE_TO_SET_OPTION is thrown.
+  Check if the parameter Checkable_rwlock::Guard was able to acquire
+  a read lock on `plugin_running_lock`.
+  This function must only be used by check and update options
+  functions.
+
+  If it succeeded to acquire the read lock, `true` is returned.
+  The RAII Checkable_rwlock::Guard object will keep the acquired
+  lock until it leaves scope, either by success or by any error that
+  might occur.
+
+  If a read lock was not acquired, `false` is returned.
+  That means that there is already a write lock acquired by someone
+  else. The error ER_UNABLE_TO_SET_OPTION is thrown to the client
+  session.
-static int plugin_running_mutex_trylock() {
-  int res = 0;
-
-  if ((res = mysql_mutex_trylock(&lv.plugin_running_mutex))) {
... (truncated)
```

### File: `plugin/group_replication/src/plugin_psi.cc`

**Changed lines:**
```diff
-    key_GR_LOCK_plugin_online, key_GR_LOCK_plugin_running,
+    key_GR_LOCK_plugin_online,
+    key_GR_RWLOCK_plugin_running,
-    {&key_GR_LOCK_plugin_running, "LOCK_plugin_running", PSI_FLAG_SINGLETON, 0,
-     PSI_DOCUMENT_ME},
+    {&key_GR_RWLOCK_plugin_running, "RWLOCK_plugin_running", PSI_FLAG_SINGLETON,
+     0, PSI_DOCUMENT_ME},
```

### File: `plugin/group_replication/src/ps_information.cc`

**Changed lines:**
```diff
-  // Check if the group replication has started and a valid certifier exists
-  MUTEX_LOCK(lock, get_plugin_running_lock());
+
+  Checkable_rwlock::Guard g(*get_plugin_running_lock(),
+                            Checkable_rwlock::READ_LOCK);
+
+  DBUG_EXECUTE_IF(
+      "group_replication_get_group_member_stats_plugin_running_lock_acquired", {
+        const char act[] =
+            "now signal "
+            "signal.reached_get_group_member_stats_plugin_running_lock_"
+            "acquired "
+            "wait_for "
+            "signal.resume_get_group_member_stats_plugin_running_lock_acquired";
+        assert(!debug_sync_set_action(current_thd, STRING_WITH_LEN(act)));
+      });
+
+  /*
+    Check if the group replication is running and a valid certifier exists,
+    while plugin_running_lock is acquired.
+  */
```

### File: `plugin/group_replication/src/udf/udf_member_actions.cc`

**Changed lines:**
```diff
+  bool im_the_primary = false;
+  bool im_offline = false;
-  MUTEX_LOCK(lock, get_plugin_running_lock());
-  const bool im_the_primary =
+  /*
+    Try to acquire a read lock on the plugin_running_lock, which
+    will succeed if no write lock is acquired by START or STOP
+    GROUP_REPLICATION.
+    We cannot wait until a read lock can be acquired because that
+    can cause a deadlock between the UDF and STOP, more precisely:
+    1) STOP acquires the write lock;
+    2) UDF is called and waits for the read lock;
+    3) STOP does call `terminate_plugin_modules()` which does wait
+       that all ongoing UDFs do terminate.
+
+    If it succeeds to acquire it, a RAII Checkable_rwlock::Guard
+    object will keep the acquired lock until it leaves scope, either
+    by success or by any error that might occur.
+  */
+  Checkable_rwlock::Guard g(*get_plugin_running_lock(),
+                            Checkable_rwlock::TRY_READ_LOCK);
+  if (!g.is_rdlocked()) {
+    return_message =
+        "It cannot be called while START or STOP "
+        "GROUP_REPLICATION is ongoing.";
+    throw_error = true;
+    goto end;
+  }
+
+  im_the_primary =
-  const bool im_offline = !plugin_is_group_replication_running();
+  im_offline = !plugin_is_group_replication_running();
+  bool im_the_primary = false;
+  bool im_offline = false;
-  MUTEX_LOCK(lock, get_plugin_running_lock());
-  const bool im_the_primary =
+  /*
+    Try to acquire a read lock on the plugin_running_lock, which
+    will succeed if no write lock is acquired by START or STOP
+    GROUP_REPLICATION.
+    We cannot wait until a read lock can be acquired because that
+    can cause a deadlock between the UDF and STOP, more precisely:
+    1) STOP acquires the write lock;
+    2) UDF is called and waits for the read lock;
+    3) STOP does call `terminate_plugin_modules()` which does wait
+       that all ongoing UDFs do terminate.
+
+    If it succeeds to acquire it, a RAII Checkable_rwlock::Guard
+    object will keep the acquired lock until it leaves scope, either
+    by success or by any error that might occur.
... (truncated)
```

### File: `sql/rpl_gtid.h`

**Changed lines:**
```diff
-  enum enum_lock_type { NO_LOCK, READ_LOCK, WRITE_LOCK };
+  enum enum_lock_type { NO_LOCK, READ_LOCK, WRITE_LOCK, TRY_READ_LOCK };
+        case TRY_READ_LOCK:
+          tryrdlock();
+          break;
+        case TRY_READ_LOCK:
+    /**
+      Try to acquire a read lock, and fail if it cannot be
+      immediately granted.
+    */
+    int tryrdlock() {
+      DBUG_TRACE;
+      assert(m_lock_type == NO_LOCK);
+      int ret = m_lock.tryrdlock();
+      if (ret == 0) m_lock_type = READ_LOCK;
+      return ret;
+    }
+
```
