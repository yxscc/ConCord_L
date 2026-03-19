# Patch Context: MYSQL-GH-2d54bdb0fe15

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2d54bdb0fe155662e96639cb6f2053422059fe57

### Commit Message
```
[PATCH] Bug#37486661 ndb_metadata thread can deadlock with truncate
 table

Summary:

Prevent errors through lock corruption during TRUNCATE by not closing
and reopening the NDB shared table handler while the table is
recreated.

Problem:

When running continuous TRUNCATE SQL commands, while concurrently
performing a NDB Backup, the MySQL Server could hang or ultimately
crash. The hang and crash occurred around the same code point, at
thr_lock(..), respectively with `wait_for_lock` and `has_old_lock`.

Analysis:

The order of operations of the TRUNCATE command, at the NDB plugin
layer, can be narrowed to three main operations:

1. CLOSE table (ha_ndbcluster::close)
2. CREATE TABLE (TRUNCATE <=> DROP AND CREATE with ha_ndbcluster::create)
3. OPEN table (ha_ndbcluster::open)

By observing the patterns, it is seen that if the Table undergoing
TRUNCATE is still under BACKUP then the DROP fails and thus step (2)
returns early. This causes the NDB_SHARE, a similar table handle as
TABLE_SHARE, to continue to exist. On a success case, DROP would cause
NDB_SHARE to be marked as dropped (ref count = 0) and CREATE would
create a new NDB_SHARE. On a failed DROP case, the original NDB_SHARE
is not marked as dropped.

At this point, the OPEN step (3) is run and one of the operations is
to initialize the thr_lock data for the handler, linking it with the
NDB_SHARE thr_lock, and setting it into TL_UNLOCK. But, the NDB_SHARE
and the handler's thr_lock data was LOCK'ed (specifically
TL_WRITE_ALLOW_WRITE) therefore the aforementioned operation (set to
TL_UNLOCK) effectively tramples the current lock data.

The result is a badly cleaned and "unlocked" lock. The subsequent
operations on that Table that require SQL locks might find the two
problematic scenarios:

1. Found old lock with an owner and will wait thus, but that owner has
already exited and trampled the lock

2. Will find old lock with some bad data and will SIGSEGV when reading
the owner.

Solution:

Going back the call trace
```

### File: `mysql-test/suite/ndb/r/ndb_truncate_fail.result`

**Changed lines:**
```diff
+# [connection default]
+CALL create_tables(20);
+CALL insert_row(20);
+SELECT COUNT(*) FROM t1;
+COUNT(*)
+1
+SELECT COUNT(*) FROM t20;
+COUNT(*)
+1
+SET GLOBAL ndb_metadata_sync = 'ON';
+# Start truncating
+CALL truncate_list(1,10);
+# Now fail all drops (1st phase of truncate)
+SET @saved_debug = @@GLOBAL.debug;
+SET @@GLOBAL.debug = '+d,ndb_fail_drop';
+CALL truncate_list(11, 20);
+ERROR HY000: Got error 761 'Unable to drop table as backup is in progress' from NDBCLUSTER
+CALL truncate_list(11, 20);
+ERROR HY000: Got error 761 'Unable to drop table as backup is in progress' from NDBCLUSTER
+# t1->t10 must have been truncated
+SELECT COUNT(*) FROM t1;
+COUNT(*)
+0
+SELECT COUNT(*) FROM t10;
+COUNT(*)
+0
+# t11->t20 must have failed
+SELECT COUNT(*) FROM t11;
+COUNT(*)
+1
+SELECT COUNT(*) FROM t20;
+COUNT(*)
+1
+# [connection server1]
+SET DEBUG_SYNC='truncate_stop_after_execute SIGNAL signal1 WAIT_FOR go_signal1';
+CALL truncate_list(1,20);
+# [connection server2]
+CALL truncate_list(1,20);
+# [connection default]
+SET DEBUG_SYNC='now SIGNAL go_signal1';
+# [connection server1]
+ERROR HY000: Got error 761 'Unable to drop table as backup is in progress' from NDBCLUSTER
+# [connection server2]
+# [connection server1]
+SET DEBUG_SYNC='truncate_stop_after_execute SIGNAL signal1 WAIT_FOR go_signal1';
+CALL truncate_list(1,20);
+# [connection server2]
+CALL truncate_list(1,20);
+# [connection default]
+SET DEBUG_SYNC='now SIGNAL go_signal1';
... (truncated)
```

### File: `mysql-test/suite/ndb/t/ndb_truncate_fail.test`

**Changed lines:**
```diff
+--source include/have_ndb.inc
+--source include/have_debug.inc
+
+connect(server1,127.0.0.1,root,,test,$MASTER_MYPORT,);
+connect(server2,127.0.0.1,root,,test,$MASTER_MYPORT1,);
+--echo # [connection default]
+--connection default
+
+--disable_query_log
+DELIMITER //;
+CREATE PROCEDURE create_tables (IN ntables INT)
+BEGIN
+  SET @idx = 1;
+  WHILE @idx <= ntables DO
+    SET @pstmt = CONCAT('CREATE TABLE t', @idx, ' (a INT PRIMARY KEY AUTO_INCREMENT, c CHAR(3)) ENGINE = NDB');
+    PREPARE stmt FROM @pstmt;
+    EXECUTE stmt;
+    DEALLOCATE PREPARE stmt;
+    SET @idx = @idx + 1;
+  END WHILE;
+END //
+
+CREATE PROCEDURE drop_tables (IN ntables INT)
+BEGIN
+  SET @idx = 1;
+  WHILE @idx <= ntables DO
+    SET @pstmt = CONCAT('DROP TABLE t', @idx);
+    PREPARE stmt FROM @pstmt;
+    EXECUTE stmt;
+    DEALLOCATE PREPARE stmt;
+    SET @idx = @idx + 1;
+  END WHILE;
+END //
+
+CREATE PROCEDURE insert_row (IN ntables INT)
+BEGIN
+  SET @idx = 1;
+  WHILE @idx <= ntables DO
+    SET @pstmt = CONCAT('INSERT INTO t', @idx, ' (c) VALUES (\'val\')');
+    PREPARE stmt FROM @pstmt;
+    EXECUTE stmt;
+    DEALLOCATE PREPARE stmt;
+    SET @idx = @idx + 1;
+  END WHILE;
+END //
+
+CREATE PROCEDURE truncate_list(IN first_tab_idx INT, IN last_tab_idx INT)
+BEGIN
+  SET @idx = first_tab_idx;
+  WHILE @idx <= last_tab_idx DO
... (truncated)
```

### File: `storage/ndb/plugin/ha_ndbcluster.cc`

**Changed lines:**
```diff
-  ndb_log_info("Creating table '%s.%s'", dbname, tabname);
+  {
+    const int sql_cmd = thd_sql_command(thd);
+    ndb_log_info("%s table '%s.%s'",
+                 sql_cmd == SQLCOM_TRUNCATE ? "Truncating" : "Creating", dbname,
+                 tabname);
+  }
-
-  // Close the table, will always return 0
-  (void)close();
+#ifndef NDEBUG
+  const NDB_SHARE *old_share_ptr_for_sanity_check = m_share;
+#endif
-  // Open the table again even if the truncate failed, the caller
-  // expect the table to be open. Report any error during open.
-  const int open_error = open(table->s->normalized_path.str, 0, 0, table_def);
+  DBUG_PRINT("debug", ("truncate res: %d", truncate_error));
+#ifndef NDEBUG
+  /**
+   * This sync point is used by tests that want to assess the
+   * concurrency of the truncate, specially the correct state of the
+   * THR_LOCK_DATA (m_lock) to avoid deadlocks.
+   */
+  if (current_thd) DEBUG_SYNC(current_thd, "truncate_stop_after_execute");
+  /**
+   * create() creates a new ndb_share, but it is NOT set as this
+   * handler's m_share, because the currently opened ndb_share is the
+   * old one. This old share will thus be released through the closing
+   * of this handler's usage of the table. Following is a sanity check
+   * that this handler's share pointer does not change despite there
+   * being a new share.
+   */
+  if (unlikely(old_share_ptr_for_sanity_check != m_share)) {
+    ndb_log_error(
+        "Fatal! Truncate table re-create modified "
+        "the handler's currently opened share pointer.");
+    abort();
+  }
+#endif
-  if (truncate_error) return truncate_error;
-  return open_error;
+  return truncate_error;
+  DBUG_EXECUTE_IF("ndb_fail_drop", {
+    // Simulate failure. A bogus error code will be set on the caller.
+    return false;
+  });
+
+  DBUG_EXECUTE_IF("ndb_fail_drop", {
+    int *ec = const_cast<int *>(&dict_error_code);
+    // backup in progress (e.g.)
... (truncated)
```

### File: `storage/ndb/plugin/ndb_share.cc`

**Changed lines:**
```diff
+static void check_unused_thr_lock(THR_LOCK *thr_lock) {
+  /**
+   * Check thr_lock is not involved in any locking before deleting.
+   * SQL code uses thr_lock structures to hold tables while operations
+   * are taking place. If there are still threads holding the
+   * NDB_SHARE, then it must not be destroyed, or else the lock_data
+   * is left in a dangling state and a future acquiree might deadlock
+   * indefinitely.
+   */
+  if (unlikely((thr_lock->read_wait.data != nullptr) ||
+               (thr_lock->read.data != nullptr) ||
+               (thr_lock->write_wait.data != nullptr) ||
+               (thr_lock->write.data != nullptr))) {
+    ndb_log_error(
+        "Fatal! NDB_SHARE is being destroyed while locked via SQL thr_lock. "
+        "Lock data:\n"
+        "  read_wait: %p, read: %p, write_wait: %p, write: %p",
+        thr_lock->read_wait.data, thr_lock->read.data,
+        thr_lock->write_wait.data, thr_lock->write.data);
+    abort();
+  }
+}
+
+  check_unused_thr_lock(&lock);
+
+
+void NDB_SHARE::dbg_print_locks(const NDB_SHARE *share) {
+  DBUG_PRINT(
+      "NDB_SHARE",
+      ("{\n  table: %s.%s,\n  lock: %p,\n  mutex: %p,\n  write: %p,\n  "
+       "write_wait: %p,\n  read: %p,  read_wait: %p\n}",
+       share->db, share->table_name, &(share->lock), &(share->lock.mutex),
+       share->lock.write.data, share->lock.write_wait.data,
+       share->lock.read.data, share->lock.read_wait.data));
+}
```

### File: `storage/ndb/plugin/ndb_share.h`

**Changed lines:**
```diff
+
+  static void dbg_print_locks(const NDB_SHARE *share);
```
