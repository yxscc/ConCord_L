# Patch Context: MYSQL-GH-b9c90381f5c1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b9c90381f5c182f4a2a94a74a68e03bdb407de98

### Commit Message
```
[PATCH] BUG#13779291: RACE CONDITION AROUND ROTATE RELAY LOGS & FLUSH
 LOGS This is part 4 of the patch. It fixes the actual bug. Problem:
 Master_info::mi_description_event was accessed by concurrent threads without
 a lock. This caused random crashes. Fix: Protect
 Master_info::mi_description_event by Master_info::data_lock. (Why this lock
 and not any other? 1. Master_info::data_lock is, in general, the correct lock
 to use for data that belongs to Master_info. 2. the lock is already held in
 all time-critical places where mi_description_event is used, so this should
 not degrade performance.) The fix has two parts:  1. Add assertion in
 Master_info::[set|get]_mi_description_event     to ensure the lock is held. 
 2. Acquire the lock in all places that need it.

---
 .../rpl_stress_flush_rotate_relay_log.result  |  20 +++
 .../t/rpl_stress_flush_rotate_relay_log.test  | 148 ++++++++++++++++++
 sql/binlog.cc                                 | 106 ++++++++-----
 sql/binlog.h                                  |  10 +-
 sql/rpl_mi.h                                  |   2 +
 sql/rpl_slave.cc                              | 120 ++++++++------
 sql/sql_reload.cc                             |   3 +
 7 files changed, 323 insertions(+), 86 deletions(-)
 create mode 100644 mysql-test/suite/rpl/r/rpl_stress_flush_rotate_relay_log.result
 create mode 100644 mysql-test/suite/rpl/t/rpl_stress_flush_rotate_relay_log.test
```

### File: `mysql-test/suite/rpl/r/rpl_stress_flush_rotate_relay_log.result`

**Changed lines:**
```diff
+==== Configure ====
+==== Initialize ====
+include/master-slave.inc
+Warnings:
+Note	1756	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1757	Storing MySQL user name or password information in the master.info repository is not secure and is therefore not recommended. Please see the MySQL Manual for more about this issue and possible alternatives.
+[connection master]
+CREATE TABLE t1 (a VARCHAR(600)) ENGINE = InnoDB;
+CREATE TABLE t2 (a INT) ENGINE = InnoDB;
+SET @@GLOBAL.DEBUG='d,rotate_slave_debug_group';
+include/stop_slave.inc
+==== Generate load on master ====
+==== Process load and execute FLUSH RELAY LOGS on slave ====
+include/stop_slave.inc
+include/start_slave.inc
+==== Sanity check ====
+include/diff_tables.inc [master:t1, slave:t1]
+==== Clean up ====
+DROP TABLE t1, t2;
+include/rpl_end.inc
```

### File: `mysql-test/suite/rpl/t/rpl_stress_flush_rotate_relay_log.test`

**Changed lines:**
```diff
+# ==== Purpose ====
+#
+# Check that FLUSH RELAY LOGS can run in parallel with the IO thread
+# while the IO thread rotates the relay log.
+#
+# There used to be several races in this area, causing the server to
+# crash.  We check this by creating high concurrency between FLUSH
+# RELAY LOGS and rotation, by making the slave rotate after every
+# event and at the same time throwing many FLUSH RELAY LOGS on it.
+#
+# ==== Implementation ====
+#
+# 1. Stop the slave.
+# 2. Create a table on the master.
+# 3. Insert many rows in the table.
+# 4. Start the slave.
+# 5. Until the slave has caught up with the master, repeatedly execute
+#    FLUSH RELAY LOGS in five concurrent connections.
+#
+# ==== References ====
+#
+# BUG#13779291: Race condition around rotate relay logs & flush logs
+
+--source include/have_innodb.inc
+--source include/have_debug.inc
+
+--echo ==== Configure ====
+
+# The master will repeatedly insert one row in the table, for at most
+# $max_seconds and at most $max_iterations iterations.
+
+# The slave will run FLUSH RELAY LOGS in $n_concurrent_flush_logs
+# concurrent connections, for at most $max_seconds and at most
+# $max_iterations iterations.
+
+--let $max_iterations= 1000
+--let $max_seconds= 60
+--let $n_concurrent_flush_logs= 5
+
+--echo ==== Initialize ====
+
+--let $rpl_extra_connections_per_server= $n_concurrent_flush_logs
+--source include/master-slave.inc
+
+CREATE TABLE t1 (a VARCHAR(600)) ENGINE = InnoDB;
+CREATE TABLE t2 (a INT) ENGINE = InnoDB;
+
+# Make the slave rotate the relay log when it is longer than 500
+# bytes, i.e., after every event.
+--sync_slave_with_master
... (truncated)
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
+#include "rpl_mi.h"
-bool MYSQL_BIN_LOG::append_event(Log_event* ev)
+#ifdef HAVE_REPLICATION
+/**
+  Called after an event has been written to the relay log by the IO
+  thread.  This flushes and possibly syncs the file (according to the
+  sync options), rotates the file if it has grown over the limit, and
+  finally calls signal_update().
+
+  @note The caller must hold LOCK_log before invoking this function.
+
+  @param mi Master_info for the IO thread.
+  @param need_data_lock If true, mi->data_lock will be acquired if a
+  rotation is needed.  Otherwise, mi->data_lock must be held by the
+  caller.
+
+  @retval false success
+  @retval true error
+*/
+bool MYSQL_BIN_LOG::after_append_to_relay_log(Master_info *mi)
+{
+  DBUG_ENTER("MYSQL_BIN_LOG::after_append_to_relay_log");
+  DBUG_PRINT("info",("max_size: %lu",max_size));
+
+  // Check pre-conditions
+  mysql_mutex_assert_owner(&LOCK_log);
+  mysql_mutex_assert_owner(&mi->data_lock);
+  DBUG_ASSERT(is_relay_log);
+  DBUG_ASSERT(current_thd->system_thread == SYSTEM_THREAD_SLAVE_IO);
+
+  // Flush and sync
+  bool error= false;
+  if (flush_and_sync(0) == 0)
+  {
+    // If relay log is too big, rotate
+    if ((uint) my_b_append_tell(&log_file) >
+        DBUG_EVALUATE_IF("rotate_slave_debug_group", 500, max_size))
+    {
+      error= new_file_without_locking(mi->get_mi_description_event());
+    }
+  }
+
+  signal_update();
+
+  DBUG_RETURN(error);
+}
+
+
+bool MYSQL_BIN_LOG::append_event(Log_event* ev, Master_info *mi)
-  bool error = 0;
... (truncated)
```

### File: `sql/binlog.h`

**Changed lines:**
```diff
+class Master_info;
-  bool append_buffer(const char* buf, uint len);
-  bool append_event(Log_event* ev);
+#ifdef HAVE_REPLICATION
+  bool append_buffer(const char* buf, uint len, Master_info *mi);
+  bool append_event(Log_event* ev, Master_info *mi);
+private:
+  bool after_append_to_relay_log(Master_info *mi);
+#endif // ifdef HAVE_REPLICATION
+public:
```

### File: `sql/rpl_mi.h`

**Changed lines:**
```diff
+    mysql_mutex_assert_owner(&data_lock);
+    mysql_mutex_assert_owner(&data_lock);
```

### File: `sql/rpl_slave.cc`

**Changed lines:**
```diff
+  mysql_mutex_lock(&mi->data_lock);
+    mysql_mutex_unlock(&mi->data_lock);
+
+  mysql_mutex_unlock(&mi->data_lock);
+
-  
+
+  The caller must hold mi->data_lock before invoking this function.
+
+  mysql_mutex_assert_owner(&mi->data_lock);
-      if (unlikely(rli->relay_log.append_event(ev)))
+      if (unlikely(rli->relay_log.append_event(ev, mi) != 0))
+  int binlog_version;
-  if (mi->get_mi_description_event()->binlog_version > 1)
+  mysql_mutex_lock(&mi->data_lock);
+  binlog_version= mi->get_mi_description_event()->binlog_version;
+  mysql_mutex_unlock(&mi->data_lock);
+
+  if (binlog_version > 1)
+  mysql_mutex_lock(&mi->data_lock);
+  mysql_mutex_unlock(&mi->data_lock);
+  mysql_mutex_lock(&mi->data_lock);
+  mysql_mutex_unlock(&mi->data_lock);
+
+  mysql_mutex_assert_owner(&mi->data_lock);
+
-        if (unlikely(mi->rli->relay_log.append_event(&xev)))
+        if (unlikely(mi->rli->relay_log.append_event(&xev, mi) != 0))
-        if (unlikely(mi->rli->relay_log.append_event(cev)))
+        if (unlikely(mi->rli->relay_log.append_event(cev, mi) != 0))
-        if (unlikely(mi->rli->relay_log.append_event(&aev)))
+        if (unlikely(mi->rli->relay_log.append_event(&aev, mi) != 0))
-/*
-  Start using a new binary log on the master
-
-  SYNOPSIS
-    process_io_rotate()
-    mi                  master_info for the slave
-    rev                 The rotate log event read from the binary log
+/**
+  Used by the slave IO thread when it receives a rotate event from the
+  master.
-  DESCRIPTION
-    Updates the master info with the place in the next binary
-    log where we should start reading.
-    Rotate the relay log to avoid mixed-format relay logs.
+  Updates the master info with the place in the next binary log where
+  we should start reading.  Rotate the relay log to avoid mixed-format
+  relay logs.
-  NOTES
... (truncated)
```

### File: `sql/sql_reload.cc`

**Changed lines:**
```diff
+#include "rpl_mi.h"
+    mysql_mutex_lock(&active_mi->data_lock);
+    mysql_mutex_unlock(&active_mi->data_lock);
```
