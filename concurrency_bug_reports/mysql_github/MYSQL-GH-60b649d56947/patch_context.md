# Patch Context: MYSQL-GH-60b649d56947

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/60b649d5694774af346811356dba9bbd8d8e479e

### Commit Message
```
[PATCH] Bug#13395168  IMPROVE DICT_SYS_GET_NEW_ROW_ID

Description:
  Currently dict_sys_get_new_row_id() holds dict_sys->mutex throughout
its operation of generating a new row id and flushing the row id to the
DICT_HDR_ROW_ID when the row id reaches DICT_HDR_ROW_ID_WRITE_MARGIN.

Issue:
  This leads to contention on the dict_sys->mutex. This contention is
significant when many different connections are inserting rows into
independent tables when each table has no primary key.

Fix:
  Replace the global counter dict_sys->row_id with a std::atomic. Reduce
contention on dict_sys->mutex by acquiring it only when attempting to
flush the row id to DICT_HDR_ROW_ID. Generate new row ids using atomic
compare_exchange_weak in a loop.

Note:
  The function dict_sys_set_min_next_row_id is introduced to ensure new
row_id generated is at least equal to specified value. This requirement
comes from Loader::set_sys_max_rowid and row_import_set_sys_max_row_id.

Change-Id: I31829ca4759a4b5342e27412162505c614d19e65
---
 .../suite/innodb/r/generate_new_row_id.result |  66 +++++++++
 .../suite/innodb/t/generate_new_row_id.test   | 100 +++++++++++++
 storage/innobase/ddl/ddl0bulk.cc              |   9 +-
 storage/innobase/dict/dict0boot.cc            |  12 +-
 storage/innobase/dict/dict0dict.cc            |  80 ++++++++--
 storage/innobase/include/dict0boot.h          |  10 +-
 storage/innobase/include/dict0boot.ic         |  42 ++++--
 storage/innobase/include/dict0dict.h          |  73 +++++----
 storage/innobase/row/row0import.cc            |  10 +-
 unittest/gunit/innodb/CMakeLists.txt          |   1 +
 unittest/gunit/innodb/dict0boot-t.cc          | 138 ++++++++++++++++++
 11 files changed, 451 insertions(+), 90 deletions(-)
 create mode 100644 mysql-test/suite/innodb/r/generate_new_row_id.result
 create mode 100644 mysql-test/suite/innodb/t/generate_new_row_id.test
 create mode 100644 unittest/gunit/innodb/dict0boot-t.cc
```

### File: `mysql-test/suite/innodb/r/generate_new_row_id.result`

**Changed lines:**
```diff
+CREATE PROCEDURE populate_table(IN table_name VARCHAR(2), IN num_records INT)
+BEGIN
+DECLARE row_value INT DEFAULT 0;
+DECLARE value_list VARCHAR(10000) DEFAULT "";
+WHILE row_value < num_records - 1 DO
+SET value_list = CONCAT(value_list, "(", row_value, "),");
+SET row_value = row_value + 1;
+END WHILE;
+SET value_list = CONCAT(value_list, "(", row_value, ")");
+SET @sql = CONCAT("INSERT INTO ", table_name, " VALUES ", value_list);
+PREPARE stmt FROM @sql;
+EXECUTE stmt;
+DEALLOCATE PREPARE stmt;
+END//
+# Case 1: Sequential generation of row id
+CREATE TABLE t1 (c1 INT);
+CALL populate_table("t1", 100);
+SELECT COUNT(*) FROM t1;
+COUNT(*)
+100
+CHECK TABLE t1;
+Table	Op	Msg_type	Msg_text
+test.t1	check	status	OK
+DROP TABLE t1;
+# Case 2: Parallel generation of row id
+# Case 2.1: 1 table
+CREATE TABLE t1 (c1 INT);
+CALL populate_table("t1", 100);
+CALL populate_table("t1", 100);
+CALL populate_table("t1", 100);
+SELECT COUNT(*) FROM t1;
+COUNT(*)
+300
+CHECK TABLE t1;
+Table	Op	Msg_type	Msg_text
+test.t1	check	status	OK
+DROP TABLE t1;
+# Case 2.2: 3 tables
+CREATE TABLE t1 (c1 INT);
+CREATE TABLE t2 (c1 INT);
+CREATE TABLE t3 (c1 INT);
+CALL populate_table("t1", 100);
+CALL populate_table("t2", 100);
+CALL populate_table("t3", 100);
+SELECT COUNT(*) FROM t1;
+COUNT(*)
+100
+CHECK TABLE t1;
+Table	Op	Msg_type	Msg_text
+test.t1	check	status	OK
... (truncated)
```

### File: `mysql-test/suite/innodb/t/generate_new_row_id.test`

**Changed lines:**
```diff
+# This is a simple test to check row id generation
+
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+
+# Helper procedure to insert `num_records` into `table_name` as a single insert
+DELIMITER //;
+CREATE PROCEDURE populate_table(IN table_name VARCHAR(2), IN num_records INT)
+BEGIN
+  DECLARE row_value INT DEFAULT 0;
+  DECLARE value_list VARCHAR(10000) DEFAULT "";
+
+  WHILE row_value < num_records - 1 DO
+    SET value_list = CONCAT(value_list, "(", row_value, "),");
+    SET row_value = row_value + 1;
+  END WHILE;
+
+  SET value_list = CONCAT(value_list, "(", row_value, ")");
+  SET @sql = CONCAT("INSERT INTO ", table_name, " VALUES ", value_list);
+  PREPARE stmt FROM @sql;
+  EXECUTE stmt;
+  DEALLOCATE PREPARE stmt;
+
+END//
+DELIMITER ;//
+
+--echo # Case 1: Sequential generation of row id
+CREATE TABLE t1 (c1 INT);
+CALL populate_table("t1", 100);
+SELECT COUNT(*) FROM t1;
+CHECK TABLE t1;
+
+DROP TABLE t1;
+
+--echo # Case 2: Parallel generation of row id
+--echo # Case 2.1: 1 table
+CREATE TABLE t1 (c1 INT);
+
+connect (conn1, localhost, root,,);
+connect (conn2, localhost, root,,);
+connect (conn3, localhost, root,,);
+
+--connection conn1
+--send CALL populate_table("t1", 100)
+--connection conn2
+--send CALL populate_table("t1", 100)
+--connection conn3
+--send CALL populate_table("t1", 100)
+
+--connection conn1
... (truncated)
```

### File: `storage/innobase/ddl/ddl0bulk.cc`

**Changed lines:**
```diff
-  dict_sys_mutex_enter();
-
-  if (max_rowid >= dict_sys->row_id) {
-    dict_sys->row_id = max_rowid + 1;
-    dict_hdr_flush_row_id();
-  }
-
-  dict_sys_mutex_exit();
+  dict_sys_set_min_next_row_id(max_rowid + 1);
```

### File: `storage/innobase/dict/dict0boot.cc`

**Changed lines:**
```diff
-void dict_hdr_flush_row_id(void) {
+void dict_sys_t::dict_hdr_flush_row_id() {
-  id = dict_sys->row_id;
+  id = dict_sys->row_id.load();
-dberr_t dict_boot(void) {
+dberr_t dict_boot() {
-  dict_sys->row_id =
+  dict_sys->row_id.store(
-                         DICT_HDR_ROW_ID_WRITE_MARGIN);
+                         DICT_HDR_ROW_ID_WRITE_MARGIN));
-dberr_t dict_create(void) {
+dberr_t dict_create() {
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
-static void dict_persist_update_log_margin(void);
+static void dict_persist_update_log_margin();
-void dict_mutex_enter_for_mysql(void) { dict_sys_mutex_enter(); }
+void dict_mutex_enter_for_mysql() { dict_sys_mutex_enter(); }
-void dict_mutex_exit_for_mysql(void) { dict_sys_mutex_exit(); }
+void dict_mutex_exit_for_mysql() { dict_sys_mutex_exit(); }
-void dict_init(void) {
+void dict_init() {
-  dict_sys = static_cast<dict_sys_t *>(
-      ut::zalloc_withkey(UT_NEW_THIS_FILE_PSI_KEY, sizeof(*dict_sys)));
-
-  UT_LIST_INIT(dict_sys->table_LRU);
-  UT_LIST_INIT(dict_sys->table_non_LRU);
+  dict_sys = ut::new_withkey<dict_sys_t>(UT_NEW_THIS_FILE_PSI_KEY);
-void dict_persist_init(void) {
+void dict_persist_init() {
-void dict_persist_close(void) {
+void dict_persist_close() {
-void dict_ind_init(void) {
+void dict_ind_init() {
-void dict_ind_free(void) {
+void dict_ind_free() {
-void dict_close(void) {
+void dict_close() {
-  ut::free(dict_sys);
+  ut::delete_(dict_sys);
+
+static void dict_sys_set_min_id_on_disc(row_id_t needed_id) {
+  ut_a_eq(needed_id % DICT_HDR_ROW_ID_WRITE_MARGIN, 0);
+
+  /* Margin less than global row_id is already on disc */
+  if (needed_id < dict_sys->row_id.load()) {
+    return;
+  }
+
+  dict_sys_mutex_enter();
+
+  auto seen_in_ram = dict_sys->row_id.load();
+
+  /* Margin less than seen_in_ram is already on disc */
+  while (seen_in_ram <= needed_id) {
+    /* Bump the in-memory value to the rounded one we need to store. This should
+    also pause threads in dict_sys_get_new_row_id, as we hold the mutex. This is
+    important that they are paused, because we don't want anyone to use such
+    high ids until we write to disc. (Note in case seen_in_ram == needed_id this
+    will succeed, too) */
+    if (dict_sys->row_id.compare_exchange_weak(seen_in_ram, needed_id)) {
+      /* so, at the moment dict_sys->row_id == needed_id, and we hold the mutex,
+      so this can't change. The situation here is analogous to that in
+      dict_sys_get_new_row_id when we hold the mutex and see the row_id % MARGIN
... (truncated)
```

### File: `storage/innobase/include/dict0boot.h`

**Changed lines:**
```diff
-
-/** Writes the current value of the row id counter to the dictionary header file
- page. */
-void dict_hdr_flush_row_id(void);
-static inline row_id_t dict_sys_get_new_row_id(void);
+static inline row_id_t dict_sys_get_new_row_id();
-[[nodiscard]] dberr_t dict_boot(void);
+[[nodiscard]] dberr_t dict_boot();
-[[nodiscard]] dberr_t dict_create(void);
+[[nodiscard]] dberr_t dict_create();
```

### File: `storage/innobase/include/dict0boot.ic`

**Changed lines:**
```diff
-static inline row_id_t dict_sys_get_new_row_id(void) {
-  row_id_t id;
-
-  dict_sys_mutex_enter();
-
-  id = dict_sys->row_id;
-
-  if (0 == (id % DICT_HDR_ROW_ID_WRITE_MARGIN)) {
-    dict_hdr_flush_row_id();
+static inline row_id_t dict_sys_get_new_row_id() {
+  row_id_t id = dict_sys->row_id.load();
+  while (true) {
+    if ((id % DICT_HDR_ROW_ID_WRITE_MARGIN) == 0) {
+      dict_sys_mutex_enter();
+      id = dict_sys->row_id.load();
+
+      if ((id % DICT_HDR_ROW_ID_WRITE_MARGIN) == 0) {
+        dict_sys->dict_hdr_flush_row_id();
+        dict_sys->row_id.store(id + 1, std::memory_order_release);
+
+        dict_sys_mutex_exit();
+        return id;
+      } else if (dict_sys->row_id.compare_exchange_weak(id, id + 1)) {
+        /* We could release the mutex and continue. Instead we prefer to improve
+        the chances of successful CAS by holding the mutex. Other threads like
+        us have waited for the mutex to be released by the thread doing the slow
+        dict_hdr_flush_row_id() and now all of us compete to get a row id. So we
+        use the mutex to avoid competition. */
+        dict_sys_mutex_exit();
+        return id;
+      }
+
+      dict_sys_mutex_exit();
+    } else if (dict_sys->row_id.compare_exchange_weak(id, id + 1)) {
+      return id;
+    }
-
-  dict_sys->row_id++;
-
-  dict_sys_mutex_exit();
-
-  return (id);
```

### File: `storage/innobase/include/dict0dict.h`

**Changed lines:**
```diff
-void dict_init(void);
+void dict_init();
-void dict_close(void);
+void dict_close();
-void dict_persist_init(void);
+void dict_persist_init();
-void dict_persist_close(void);
+void dict_persist_close();
-static inline ulint dict_index_get_space_reserve(void);
+static inline ulint dict_index_get_space_reserve();
-void dict_mutex_enter_for_mysql(void);
+void dict_mutex_enter_for_mysql();
-void dict_mutex_exit_for_mysql(void);
+void dict_mutex_exit_for_mysql();
-  DictSysMutex mutex;          /*!< mutex protecting the data
-                               dictionary; protects also the
-                               disk-based dictionary system tables;
-                               this mutex serializes CREATE TABLE
-                               and DROP TABLE, as well as reading
-                               the dictionary data for a table from
-                               system tables */
-#endif                         /* !UNIV_HOTBACKUP */
-  row_id_t row_id;             /*!< the next row id to assign;
-                               NOTE that at a checkpoint this
-                               must be written to the dict system
-                               header and flushed to a file; in
-                               recovery this must be derived from
-                               the log records */
-  hash_table_t *table_hash;    /*!< hash table of the tables, based
-                               on name */
-  hash_table_t *table_id_hash; /*!< hash table of the tables, based
-                               on id */
-  size_t size;                 /*!< varying space in bytes occupied
-                               by the data dictionary table and
-                               index objects */
+  /** mutex protecting the data dictionary; protects also the disk-based
+  dictionary system tables; this mutex serializes CREATE TABLE and DROP TABLE,
+  as well as reading the dictionary data for a table from system tables */
+  DictSysMutex mutex;
+
+  /** Writes the current value of the row id counter to the dictionary header
+  file page. */
+  virtual void dict_hdr_flush_row_id();
+
+  virtual ~dict_sys_t() = default;
+#endif /* !UNIV_HOTBACKUP */
+
+  /** the next row id to assign; NOTE: we only update the DICT_HDR_ROW_ID header
+  once for every DICT_HDR_ROW_ID_WRITE_MARGIN increments, which means that after
+  crash recovery the value found in this header might be smaller than the value
... (truncated)
```

### File: `storage/innobase/row/row0import.cc`

**Changed lines:**
```diff
-
-    dict_sys_mutex_enter();
-
-    if (row_id >= dict_sys->row_id) {
-      dict_sys->row_id = row_id + 1;
-      dict_hdr_flush_row_id();
-    }
-
-    dict_sys_mutex_exit();
+    dict_sys_set_min_next_row_id(row_id + 1);
```

### File: `unittest/gunit/innodb/CMakeLists.txt`

**Changed lines:**
```diff
+  dict0boot
```

### File: `unittest/gunit/innodb/dict0boot-t.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2025 Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+/* See http://code.google.com/p/googletest/wiki/Primer */
+
+#include <gtest/gtest.h>
+
+#include <chrono>
+#include <random>
+#include <thread>
+
+#include "storage/innobase/include/dict0boot.h"
+#include "storage/innobase/include/dict0dict.h"
+#include "storage/innobase/include/sync0types.h"
+#include "storage/innobase/include/ut0mutex.h"
+
+constexpr int num_workers = 64;
+constexpr int num_ids_per_worker = 1000;
+
+/** Number of times the row_id is bumped */
+constexpr int num_bumps = 64;
+/** Bump the row_id by bump_size * {0, 1, 2, .. num_bumps} */
+constexpr int bump_size = 100;
+
+typedef std::vector<row_id_t> worker_result;
+
+namespace innodb_dict0boot_unittest {
+struct dict_sys_unittest_t : public dict_sys_t {
+  void dict_hdr_flush_row_id() override {
+    static std::random_device rd;
... (truncated)
```
