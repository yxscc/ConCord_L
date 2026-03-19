# Patch Context: MYSQL-GH-3e6e69e17ef6

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3e6e69e17ef6be59a61fd4081fbd2ce0c03980ff

### Commit Message
```
[PATCH] Bug#36511673 MLOG_FILE_EXTEND log record is not redo logged
 for System tablespace

Following two observations are reported in this bug.

1. Change buffer is a B-Tree that is persisted in the System tablespace.
   If innodb_file_per_table is turned OFF then tables are created in the
   system tablespace.
   Any of the above two may cause Innodb to extend the system
   tablespace but InnoDB stopped producing the MLOG_FILE_EXTEND log
   record type for the system tablespaces through WL#13782/RB#23888.
   The rationale of doing this change was clarified in the code
   comments but it doesn't justify of doing this change. We can easily
   see the system tablespace extending second case when
   innodb_file_per_table is turned off.

2. Right after extending the space size we were not updating the
   space and node(s) size variables under the shard mutex. This may
   cause IO thread(s) believing that space size and accumulated nodes
   size differ when it calls Fil_shard::validate() method.

Fix
====
1. Removed the artificial restriction of not producing the
   MLOG_FILE_EXTEND log record for the system tablespace as well.
   Also the tablespace scanning system doesn't track the system
   tablespace. Therefore, added a check to skip looking for
   system tablespace in fil_tablespace_redo_extend method.

2. Update the node and space size together under the shard mutex.
   Since we had shard handle so replaced the fil_flush() call with
   space_flush() that doesn't make any difference.

Added a test case to demonstrate that system tablespace extends when
the change buffer grows.

Change-Id: Icf53861c434565b98a22e949045393f98f9d27a9
---
 .../create_table_sys_tablespace_extend.result |  39 +++
 .../r/ibuf_sys_tablespace_extend.result       |  81 +++++++
 .../t/create_table_sys_tablespace_extend.test |  72 ++++++
 .../innodb/t/ibuf_sys_tablespace_extend.test  | 224 ++++++++++++++++++
 storage/innobase/fil/fil0fil.cc               |  86 ++++---
 5 files changed, 463 inse
```

### File: `mysql-test/suite/innodb/r/create_table_sys_tablespace_extend.result`

**Changed lines:**
```diff
+# Initialize new data directory...
+# Restart on the new data directory...
+# restart: --datadir=tmp/test_data_dir --log-error=my_restart.err
+SELECT @@GLOBAL.innodb_redo_log_capacity;
+@@GLOBAL.innodb_redo_log_capacity
+10485760
+SELECT @@GLOBAL.innodb_data_file_path;
+@@GLOBAL.innodb_data_file_path
+ibdata1:12M:autoextend
+# Disable page cleaner to have redo logs for recovery later on
+SET GLOBAL innodb_dict_stats_disabled_debug = 1;
+SET GLOBAL innodb_master_thread_disabled_debug = 1;
+SET GLOBAL debug = "+d,disable_se_persists_gtid";
+FLUSH ENGINE LOGS;
+SET GLOBAL debug = "+d,gtid_persist_flush_disable";
+SET GLOBAL innodb_log_checkpoint_now = 1;
+SET GLOBAL innodb_page_cleaner_disabled_debug = 1;
+SET GLOBAL innodb_checkpoint_disabled = 1;
+SET GLOBAL innodb_purge_stop_now = 1;
+SET @@GLOBAL.DEBUG='+d,ib_redo_log_system_tablespace_expansion';
+SET GLOBAL innodb_limit_optimistic_insert_debug=2;
+CREATE TABLE t1 (id INT NOT NULL AUTO_INCREMENT, name VARCHAR(50),
+PRIMARY KEY (`id`)) TABLESPACE=innodb_system;
+INSERT INTO t1 VALUES(0, REPEAT('a', 50));
+#
+# Insert 2^8 records
+#
+Pattern "System tablespace expansion is redo logged" found
+SET @@GLOBAL.DEBUG='-d,ib_redo_log_system_tablespace_expansion';
+# Verify no issues observed during crash recovery
+# Kill and restart: --datadir=tmp/test_data_dir --log-error=temp/mysqld_test.err
+SELECT * FROM t1 ORDER BY id LIMIT 1;
+id	name
+1	aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
+DROP TABLE t1;
+#
+# Cleanup
+#
+# restart:
```

### File: `mysql-test/suite/innodb/r/ibuf_sys_tablespace_extend.result`

**Changed lines:**
```diff
+# Initialize new data directory...
+# Restart on the new data directory...
+# restart: --datadir=tmp/test_data_dir --log-error=my_restart.err
+SET GLOBAL innodb_buffer_pool_size = 1082130432;
+SET GLOBAL innodb_redo_log_capacity=52428800;
+SET GLOBAL innodb_change_buffering=all;
+SET GLOBAL innodb_change_buffer_max_size=50;
+SET GLOBAL innodb_master_thread_disabled_debug = ON;
+SELECT @@GLOBAL.innodb_buffer_pool_size;
+@@GLOBAL.innodb_buffer_pool_size
+1082130432
+SELECT @@GLOBAL.innodb_redo_log_capacity;
+@@GLOBAL.innodb_redo_log_capacity
+52428800
+SELECT @@GLOBAL.innodb_data_file_path;
+@@GLOBAL.innodb_data_file_path
+ibdata1:12M:autoextend
+SELECT @@GLOBAL.innodb_change_buffering;
+@@GLOBAL.innodb_change_buffering
+all
+SELECT @@GLOBAL.innodb_change_buffer_max_size;
+@@GLOBAL.innodb_change_buffer_max_size
+50
+SET GLOBAL innodb_disable_background_merge=ON;
+CREATE DATABASE db1;
+# Create 4 tables
+CALL db1.CreateNTables('db1', 't', 4);
+
+# Create Connection objects
+
+# Insert record in each table
+INSERT INTO db1.t1 VALUES(0, 1000 , 1, REPEAT('a', 2048), REPEAT('b', 2048));
+INSERT INTO db1.t2 VALUES(0, 1000 , 1, REPEAT('a', 2048), REPEAT('b', 2048));
+INSERT INTO db1.t3 VALUES(0, 1000 , 1, REPEAT('a', 2048), REPEAT('b', 2048));
+INSERT INTO db1.t4 VALUES(0, 1000 , 1, REPEAT('a', 2048), REPEAT('b', 2048));
+# Wait for inserts to finish
+
+# Insert total 2^8 records in each table
+CALL db1.InsertIntoRecords('db1', 't1', 8);
+CALL db1.InsertIntoRecords('db1', 't2', 8);
+CALL db1.InsertIntoRecords('db1', 't3', 8);
+CALL db1.InsertIntoRecords('db1', 't4', 8);
+
+# Wait for insert into tables to finish
+# Disable page cleaner to have redo logs for recovery later on
+SET GLOBAL innodb_dict_stats_disabled_debug = 1;
+SET GLOBAL innodb_master_thread_disabled_debug = 1;
+SET GLOBAL debug = "+d,disable_se_persists_gtid";
+FLUSH ENGINE LOGS;
+SET GLOBAL debug = "+d,gtid_persist_flush_disable";
... (truncated)
```

### File: `mysql-test/suite/innodb/t/create_table_sys_tablespace_extend.test`

**Changed lines:**
```diff
+# Bug#36511673 MLOG_FILE_EXTEND log record is not redo logged for System
+# tablespace
+# Users can create the tables in the system tablespace. System tablespace
+# may expand as the table(s) grow. This test verifies that System
+# tablespace expansion is redo logged and, crash recovery works.
+#
+--source include/linux.inc
+--source include/have_debug.inc
+--source include/have_innodb_16k.inc
+
+let $MYSQLD_DATADIR = $MYSQL_TMP_DIR/test_data_dir;
+let $MYSQLD_ERROR_LOG = $MYSQL_TMP_DIR/mysqld_test.err;
+
+# It is pre-requisite of this test to have system tablespace of default size.
+# It is possible only if test explicitly creates the new datadir for the
+# stability (e.g. test runing with --repeat option) reasons.
+--echo # Initialize new data directory...
+let $MYSQLD_EXTRA_ARGS = --innodb_page_size=16384;
+--source include/initialize_datadir.inc
+let restart_parameters = restart: --datadir=$MYSQLD_DATADIR --log-error=$MYSQLD_ERROR_LOG;
+
+--echo # Restart on the new data directory...
+--replace_result $MYSQLD_ERROR_LOG my_restart.err $MYSQLD_DATADIR tmp/test_data_dir
+--source include/restart_mysqld.inc
+
+SELECT @@GLOBAL.innodb_redo_log_capacity;
+SELECT @@GLOBAL.innodb_data_file_path;
+
+--echo # Disable page cleaner to have redo logs for recovery later on
+--source suite/innodb/include/log_disable_page_cleaners.inc
+
+SET @@GLOBAL.DEBUG='+d,ib_redo_log_system_tablespace_expansion';
+# Force to have only two records per page
+SET GLOBAL innodb_limit_optimistic_insert_debug=2;
+
+CREATE TABLE t1 (id INT NOT NULL AUTO_INCREMENT, name VARCHAR(50),
+  PRIMARY KEY (`id`)) TABLESPACE=innodb_system;
+INSERT INTO t1 VALUES(0, REPEAT('a', 50));
+
+let $max_counter=8;
+let $counter = 1;
+--echo #
+--echo # Insert 2^$max_counter records
+--echo #
+--disable_query_log
+while($counter <= $max_counter){
+  INSERT INTO t1(name) SELECT name FROM t1;
+  inc $counter;
+}
+--enable_query_log
... (truncated)
```

### File: `mysql-test/suite/innodb/t/ibuf_sys_tablespace_extend.test`

**Changed lines:**
```diff
+# Bug#36511673 MLOG_FILE_EXTEND log record is not redo logged for System
+# tablespace
+# Change buffer persists in the system tablespace. System tablespace size
+# may expand beyond the default size when then change buffer grows. This
+# test verifies that System tablespace expansion is redo logged and,
+# crash recovery works.
+
+--source include/linux.inc
+--source include/have_debug.inc
+--source include/have_innodb_16k.inc
+--source include/count_sessions.inc
+
+let $MYSQLD_DATADIR = $MYSQL_TMP_DIR/test_data_dir;
+let $MYSQLD_ERROR_LOG = $MYSQL_TMP_DIR/mysqld_test.err;
+
+# It is pre-requisite of this test to have system tablespace of default size.
+# It is possible only if test explicitly creates the new datadir for the
+# stability (e.g. runing with --repeat option) reasons.
+--echo # Initialize new data directory...
+let $MYSQLD_EXTRA_ARGS = --innodb_page_size=16384 --datadir=$MYSQLD_DATADIR --log-error=$MYSQLD_ERROR_LOG;
+--source include/initialize_datadir.inc
+let restart_parameters = restart: --datadir=$MYSQLD_DATADIR --log-error=$MYSQLD_ERROR_LOG;
+
+--echo # Restart on the new data directory...
+--replace_result $MYSQLD_ERROR_LOG my_restart.err $MYSQLD_DATADIR tmp/test_data_dir
+--source include/restart_mysqld.inc
+
+# Expand buffer pool to ~1G
+let $wait_timeout = 180;
+let $wait_condition =
+  SELECT SUBSTR(variable_value, 1, 34) = 'Completed resizing buffer pool at '
+  FROM performance_schema.global_status
+  WHERE LOWER(variable_name) = 'innodb_buffer_pool_resize_status';
+SET GLOBAL innodb_buffer_pool_size = 1082130432;
+--source include/wait_condition.inc
+SET GLOBAL innodb_redo_log_capacity=52428800;
+SET GLOBAL innodb_change_buffering=all;
+SET GLOBAL innodb_change_buffer_max_size=50;
+SET GLOBAL innodb_master_thread_disabled_debug = ON;
+
+# Verify if the values are as intended
+SELECT @@GLOBAL.innodb_buffer_pool_size;
+SELECT @@GLOBAL.innodb_redo_log_capacity;
+SELECT @@GLOBAL.innodb_data_file_path;
+SELECT @@GLOBAL.innodb_change_buffering;
+SELECT @@GLOBAL.innodb_change_buffer_max_size;
+
+SET GLOBAL innodb_disable_background_merge=ON;
+
+CREATE DATABASE db1;
... (truncated)
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
+  The caller must own the shard mutex. The mutex might be released and
+  re-acquired before returning.
+
-  ut_ad(space_id != TRX_SYS_SPACE);
-
-#ifdef UNIV_DEBUG
-#endif /*  UNIV_DEBUG */
+
+  DBUG_EXECUTE_IF(
+      "ib_redo_log_system_tablespace_expansion", if (space_id == 0) {
+        ib::info() << "System tablespace expansion is redo logged.";
+      });
-    /* Do not write redo log record for temporary tablespace
-    and the system tablespace as they don't need to be recreated.
-    Temporary tablespaces are reinitialized during startup and
-    hence need not be recovered during recovery. The system
-    tablespace is neither recreated nor resized and hence we do
-    not need to redo log any operations on it. */
-    if (!recv_recovery_is_on() && space->purpose != FIL_TYPE_TEMPORARY &&
-        space->id != TRX_SYS_SPACE) {
+    /* Do not write redo log, during replay and, for temporary tablespaces
+    because they are reinitialized during startup hence they need not be
+    recovered during replay. */
+    if (!recv_recovery_is_on() && space->purpose != FIL_TYPE_TEMPORARY) {
-
-  /* We never recreate the system tablespace. */
-  ut_a(page_id.space() != TRX_SYS_SPACE);
-
-  const auto result =
-      fil_system->get_scanned_filename_by_space_id(page_id.space());
+  dberr_t err = DB_SUCCESS;
+  if (page_id.space() == TRX_SYS_SPACE) {
+    /* System tablespace must have been loaded in the fil system at the time
+    of server start up. Tablespace scanning of the fil system doesn't expect to
+    be probed for the system tablespace. */
+    ut_a(fil_space_t::s_sys_space);
+  } else {
+    const auto result =
+        fil_system->get_scanned_filename_by_space_id(page_id.space());
-  if (result.second == nullptr) {
-    /* No files found for this tablespace ID. It's possible that the
-    files were deleted later. */
-    return ptr;
-  }
+    if (result.second == nullptr) {
+      /* No files found for this tablespace ID. It's possible that the
+      files were deleted later. */
+      return ptr;
+    }
-  dberr_t err = fil_tablespace_open_for_recovery(page_id.space());
... (truncated)
```
