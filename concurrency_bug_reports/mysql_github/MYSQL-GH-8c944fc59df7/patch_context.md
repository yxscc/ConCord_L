# Patch Context: MYSQL-GH-8c944fc59df7

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8c944fc59df74eb923f6a75a0dc2d78922ad4783

### Commit Message
```
[PATCH] Bug#35037114 Server crash in old_index != nullptr at
 my_server_abort

Issue:
  When clearing AHI index from all pages of the buffer pool, the block
  state may change to BUF_BLOCK_MEMORY before acquiring the block mutex.
  In these cases the AHI index will be null, and we must skip this block
  and go to the next instead of trying to make it null using
  btr_search_set_block_not_cached function.

Fix:
  Continue to next block after asserting that AHI index is null for
  blocks in other state (state other than BUF_BLOCK_FILE_PAGE and
  BUF_BLOCK_REMOVE_HASH).

Background:
  As indicated by AHI index's documentation, index may be modified to
  nullptr if btr_search_enabled is false and block is held in private in
  BUF_BLOCK_REMOVE_HASH state in buf_LRU_free_page(). This is what has
  happended in this scenario.

Change-Id: Ib0d07b1b1bf13c4cb8872bc06b97e95d86b74c40
---
 .../innodb/r/disable_ahi_other_blocks.result  | 42 ++++++++++
 .../t/disable_ahi_other_blocks-master.opt     |  1 +
 .../innodb/t/disable_ahi_other_blocks.test    | 78 +++++++++++++++++++
 storage/innobase/buf/buf0buf.cc               | 19 +++++
 4 files changed, 140 insertions(+)
 create mode 100644 mysql-test/suite/innodb/r/disable_ahi_other_blocks.result
 create mode 100644 mysql-test/suite/innodb/t/disable_ahi_other_blocks-master.opt
 create mode 100644 mysql-test/suite/innodb/t/disable_ahi_other_blocks.test
```

### File: `mysql-test/suite/innodb/r/disable_ahi_other_blocks.result`

**Changed lines:**
```diff
+CREATE TABLE t1 (
+id INT PRIMARY KEY
+);
+INSERT INTO t1 (id) VALUES (1);
+INSERT INTO t1 (id) SELECT (SELECT MAX(id) FROM t1)+id FROM t1;
+INSERT INTO t1 (id) SELECT (SELECT MAX(id) FROM t1)+id FROM t1;
+INSERT INTO t1 (id) SELECT (SELECT MAX(id) FROM t1)+id FROM t1;
+INSERT INTO t1 (id) SELECT (SELECT MAX(id) FROM t1)+id FROM t1;
+CREATE TABLE t2 (
+id INT PRIMARY KEY,
+c1 CHAR(250) NOT NULL DEFAULT 'a',
+c2 CHAR(250) NOT NULL DEFAULT 'a',
+c3 CHAR(250) NOT NULL DEFAULT 'a',
+c4 CHAR(250) NOT NULL DEFAULT 'a',
+c5 CHAR(250) NOT NULL DEFAULT 'a',
+c6 CHAR(250) NOT NULL DEFAULT 'a',
+c7 CHAR(250) NOT NULL DEFAULT 'a',
+c8 CHAR(250) NOT NULL DEFAULT 'a',
+c9 CHAR(250) NOT NULL DEFAULT 'a'
+);
+INSERT INTO t2 (id) SELECT id FROM t1;
+# restart: --innodb_page_size=4k --innodb_buffer_pool_chunk_size=1048576 --innodb-buffer-pool-instances=1 --innodb-buffer-pool-size=6M
+# Populate the buffer pool with pages
+SELECT COUNT(*) FROM t2;
+COUNT(*)
+16
+# Connect now before updating the global system variable
+SET DEBUG_SYNC='buf_pool_clear_hash_index_will_process_block SIGNAL found_block WAIT_FOR process_block';
+SET GLOBAL DEBUG="+d,buf_pool_clear_hash_index_check_other_blocks";
+SET GLOBAL innodb_adaptive_hash_index=OFF;
+SET DEBUG_SYNC='now WAIT_FOR found_block';
+BEGIN;
+SELECT COUNT(*) FROM t2 FOR SHARE;
+COUNT(*)
+16
+# Wait for sometime to allow conn2 to bring new pages to the buffer pool
+SET DEBUG_SYNC='now SIGNAL process_block';
+COMMIT;
+SET GLOBAL DEBUG="-d,buf_pool_clear_hash_index_check_other_blocks";
+# restart:
+DROP TABLE t1;
+DROP TABLE t2;
```

### File: `mysql-test/suite/innodb/t/disable_ahi_other_blocks-master.opt`

**Changed lines:**
```diff
+--initialize --innodb_page_size=4k
```

### File: `mysql-test/suite/innodb/t/disable_ahi_other_blocks.test`

**Changed lines:**
```diff
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+
+CREATE TABLE t1 (
+  id INT PRIMARY KEY
+);
+INSERT INTO t1 (id) VALUES (1);
+
+--let $i=0
+--let $k=4
+while($i < $k){
+  INSERT INTO t1 (id) SELECT (SELECT MAX(id) FROM t1)+id FROM t1;
+  --inc $i
+}
+
+CREATE TABLE t2 (
+  id INT PRIMARY KEY,
+  c1 CHAR(250) NOT NULL DEFAULT 'a',
+  c2 CHAR(250) NOT NULL DEFAULT 'a',
+  c3 CHAR(250) NOT NULL DEFAULT 'a',
+  c4 CHAR(250) NOT NULL DEFAULT 'a',
+  c5 CHAR(250) NOT NULL DEFAULT 'a',
+  c6 CHAR(250) NOT NULL DEFAULT 'a',
+  c7 CHAR(250) NOT NULL DEFAULT 'a',
+  c8 CHAR(250) NOT NULL DEFAULT 'a',
+  c9 CHAR(250) NOT NULL DEFAULT 'a'
+);
+INSERT INTO t2 (id) SELECT id FROM t1;
+
+--let $restart_parameters=restart: --innodb_page_size=4k --innodb_buffer_pool_chunk_size=1048576 --innodb-buffer-pool-instances=1 --innodb-buffer-pool-size=6M
+--source include/restart_mysqld.inc
+
+--echo # Populate the buffer pool with pages
+SELECT COUNT(*) FROM t2;
+
+--echo # Connect now before updating the global system variable
+--connect (conn2,localhost,root,,)
+
+# This is required here because of the `global_system_variables`
+# object which is protected using `LOCK_global_system_variables`
+# mutex. Ongoing update of the global variable will hold the
+# mutex until completion - making the new sessions wait for it
+
+# The code paths where the mutex is acquired:
+# 1. A new session is started:
+#   New session's THD::init (via plugin_thdvar_init) reads object
+# 2. A global variable is updated:
+#   sys_var::update updates the object's members
+
+--connect (conn1,localhost,root,,)
... (truncated)
```

### File: `storage/innobase/buf/buf0buf.cc`

**Changed lines:**
```diff
+  bool pause_before_processing = DBUG_EVALUATE_IF(
+      "buf_pool_clear_hash_index_check_other_blocks", true, false);
+
+        /* Identify target block and sync with test */
+        if (pause_before_processing && block->page.old &&
+            !block->page.is_dirty()) {
+          DEBUG_SYNC_C("buf_pool_clear_hash_index_will_process_block");
+          pause_before_processing = false;
+        }
+
+            /* Go to next block as AHI is already nullptr */
+            continue;
+
+  /* Main intent was to identify target block. Due to rare race conditions, such
+  block is not found. To prevent timeout, unblock in case target block is not
+  found */
+  if (pause_before_processing) {
+    DEBUG_SYNC_C("buf_pool_clear_hash_index_will_process_block");
+  }
```
