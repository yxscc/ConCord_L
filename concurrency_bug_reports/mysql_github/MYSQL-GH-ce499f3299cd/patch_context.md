# Patch Context: MYSQL-GH-ce499f3299cd

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/ce499f3299cd891f106cf08a5889040eb5c03117

### Commit Message
```
[PATCH] Bug#35221441: FLUSH TABLE FOR EXPORT can lead to deadlock

Analysis:
---------
The clone GTID thread is using atomics to manage the state of GTID
storage process. It uses gtid_executed table to store GTID sets. When
using this table it accesses table cache (table_cache_manager).
The drop table process locks all table caches in tdc_remove_table and
before removing the table it needs to close it. To do it looks it up in
dict_sys->table_LRU or dict_sys->table_non_LRU (if only for validation).
To do that it acquires dict_sys->mutex. The flush table process calls
row_quiesce_set_state which locks dict_sys->mutex as well and all
indexes of the table and waits for GTID clone process to complete
saving GTID set before chaning purge process state to running.

Problem:
--------
When gtid mode is on and there are concurrent DROP TABLE and
FLUSH TABLE then there is a possibility of deadlock between clone gtid
thread and 2 threads responsible for dropping table and flushing:
1. Clone gtid thread saving gtid and waiting for table cache lock in
Gtid_table_persistor::save.
2. Flush table thread acquired dict_sys mutex and is waiting for clone
gtid save to complete in row_quiesce_set_state.
3. Drop table thread acquired table cache lock in tdc_remove_table and
waits for dict_sys mutex in dict_table_close.

Fix:
----
Flush table thread in row_quiesce_set_state no longer waits for cloning
of GTIDs to complete.

Change-Id: Iad7d13763bff9edd93335c30c46d3995df600b91
---
 .../innodb/r/flush_drop_gtid_deadlock.result  | 28 +++++++
 .../t/flush_drop_gtid_deadlock-master.opt     |  2 +
 .../innodb/t/flush_drop_gtid_deadlock.test    | 83 +++++++++++++++++++
 sql/rpl_gtid_persist.cc                       |  2 +
 sql/sql_base.cc                               |  2 +
 storage/innobase/handler/ha_innodb.cc         |  1 +
 storage/innobase/include/trx0purge.h          |  2 +-
 storage/innobase/row/row0quiesce.cc           |  8 ++
 storage/innobase/trx/trx0purge.cc             |  6 +-
 9 fil
```

### File: `mysql-test/suite/innodb/r/flush_drop_gtid_deadlock.result`

**Changed lines:**
```diff
+SELECT @@GLOBAL.gtid_mode;
+@@GLOBAL.gtid_mode
+ON
+SELECT @@GLOBAL.enforce_gtid_consistency;
+@@GLOBAL.enforce_gtid_consistency
+ON
+CREATE TABLE t1 (c1 INT, c2 INT) engine=innodb;
+CREATE TABLE t2 (c1 INT, c2 INT) engine=innodb;
+SET GLOBAL DEBUG='+d,syncpoint_gtid_save';
+INSERT INTO t1 VALUES(2,2);
+SET DEBUG_SYNC='now WAIT_FOR reached_gtid_save';
+SET GLOBAL DEBUG='-d,syncpoint_gtid_save';
+SELECT * FROM t1;
+c1	c2
+2	2
+SELECT * FROM t2;
+c1	c2
+SET DEBUG_SYNC='before_purge_run SIGNAL reached_before_purge_run
+WAIT_FOR continue_purge_run';
+FLUSH TABLE t1 FOR EXPORT;
+SET DEBUG_SYNC='now WAIT_FOR reached_before_purge_run';
+SET DEBUG_SYNC='rm_table_tdc_locked SIGNAL reached_rm_table_tdc_locked
+WAIT_FOR continue_rm_table';
+DROP TABLE t2;
+SET DEBUG_SYNC='now WAIT_FOR reached_rm_table_tdc_locked';
+SET DEBUG_SYNC='now SIGNAL continue_gtid_save,continue_purge_run,continue_rm_table';
+SET DEBUG_SYNC='RESET';
+DROP TABLE t1;
```

### File: `mysql-test/suite/innodb/t/flush_drop_gtid_deadlock-master.opt`

**Changed lines:**
```diff
+--gtid_mode=ON
+--enforce_gtid_consistency
```

### File: `mysql-test/suite/innodb/t/flush_drop_gtid_deadlock.test`

**Changed lines:**
```diff
+#
+# Bug#35221441: FLUSH TABLE FOR EXPORT might lead to deadlock
+# When gtid mode is on and there are concurrent DROP TABLE and FLUSH TABLE then
+# there was a possibility of deadlock between clone gtid thread and 2 threads
+# responsible for dropping table and flushing:
+# clone gtid thread saving gtid and waiting for table cache lock in
+# Gtid_table_persistor::save
+# flush table thread acquired dict_sys mutex and waiting for clone gtid save to
+# complete in row_quiesce_set_state
+# drop table thread acquired table cache lock in tdc_remove_table and waits for
+# dict_sys mutex in dict_table_close.
+# Following scenario reproduces it:
+# 1. First gtid is being flushed by clone GTIDs thread.
+# 2. Flush table stops after taking dict_sys->mutex and waits for purge and clone
+#    GTID to complete.
+# 3. DROP TABLE takes exclusively all table caches and waits for dict_sys->mutex.
+# 4. Clone GTIDs thread waits for table cache to close gtid_executed table.
+#
+
+--source include/have_debug.inc
+
+# Save the initial number of concurrent sessions
+--source include/count_sessions.inc
+
+# Make sure GTID mode is on
+SELECT @@GLOBAL.gtid_mode;
+SELECT @@GLOBAL.enforce_gtid_consistency;
+
+connect(con1, localhost, root,,);
+connect(con2, localhost, root,,);
+
+CREATE TABLE t1 (c1 INT, c2 INT) engine=innodb;
+CREATE TABLE t2 (c1 INT, c2 INT) engine=innodb;
+
+# Add some data and stop in the middle of gtid save.
+SET GLOBAL DEBUG='+d,syncpoint_gtid_save';
+INSERT INTO t1 VALUES(2,2);
+SET DEBUG_SYNC='now WAIT_FOR reached_gtid_save';
+SET GLOBAL DEBUG='-d,syncpoint_gtid_save';
+
+# Use the tables (to open them and create TABLE_SHARE) to have following
+# DROP TABLE something to close.
+SELECT * FROM t1;
+SELECT * FROM t2;
+
+# Stop flush after taking dict_sys mutex
+--connection con1
+SET DEBUG_SYNC='before_purge_run SIGNAL reached_before_purge_run
+WAIT_FOR continue_purge_run';
+--send FLUSH TABLE t1 FOR EXPORT
... (truncated)
```

### File: `sql/rpl_gtid_persist.cc`

**Changed lines:**
```diff
+  CONDITIONAL_SYNC_POINT("gtid_save");
+
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
+  DEBUG_SYNC_C("rm_table_tdc_locked");
+
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+    clone_sys->get_gtid_persistor().wait_flush(false, false, nullptr);
```

### File: `storage/innobase/include/trx0purge.h`

**Changed lines:**
```diff
-void trx_purge_run(void);
+void trx_purge_run();
```

### File: `storage/innobase/row/row0quiesce.cc`

**Changed lines:**
```diff
+#include "sql/debug_sync.h"
+#include "clone0clone.h"
+    clone_sys->get_gtid_persistor().wait_flush(false, false, nullptr);
+  DEBUG_SYNC_C("before_purge_run");
+
+    // Just do the purge run without GTIDs flush. In some rare cases waiting
+    // for GTIDs flush to complete when dict_sys->mutex is already acquired
+    // and DDL is running. See i.e. Bug #110485.
```

### File: `storage/innobase/trx/trx0purge.cc`

**Changed lines:**
```diff
-void trx_purge_run(void) {
-  /* Flush any GTIDs to disk so that purge can proceed immediately. */
-  auto &gtid_persistor = clone_sys->get_gtid_persistor();
-  gtid_persistor.wait_flush(false, false, nullptr);
-
+void trx_purge_run() {
```
