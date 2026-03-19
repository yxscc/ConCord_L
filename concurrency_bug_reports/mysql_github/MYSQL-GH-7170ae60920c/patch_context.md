# Patch Context: MYSQL-GH-7170ae60920c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7170ae60920cf1fc490e2c80aba91d8f85c58e9f

### Commit Message
```
[PATCH] WL#16232 Make CREATE/DROP DATABASE DDL atomic

Problem:
--------------------------------------------------------------------
- "DROP SCHEMA/DATABASE" could leave behind a database directory
  if a crash occurred just before directory deletion step.
- "CREATE SCHEMA/DATABASE" could fail due to a pre-existing
  directory if a crash happened after directory creation.

Solution:
--------------------------------------------------------------------
- Introduce a new type of log entry "DELETE_SCHEMA_DIRECTORY_LOG"
  in the DDL_Log (an existing WAL mechanism in InnoDB) to perform
  directory deletion step.

- DROP SCHEMA:
--------------
- Updates Data Dictionary and logs "DELETE_SCHEMA_DIRECTORY_LOG" in
  the same transaction. The actual directory deletion is done as
  part of post-ddl hook, after the transaction is committed.
- In case of a crash:
  1. Before commit: The recovery rollbacks the incomplete
                    transaction.
  2. After commit:  The recovery replays the committed log and
                    deletes the schema directory.
- Complies with the behavior defined in WL#7524 i.e. If files with
  "known" extensions are present in the schema directory, the
  "DROP DATABASE" query will succeed (with a warning) but will
  not delete the directory.
- Switches to traditional/non-atomic way when executed as part of
  an upgrade.

- CREATE SCHEMA:
----------------
- Logs and commits "DELETE_SCHEMA_DIRECTORY_LOG" in n innodb
  transaction which is committed separately, independently of the
  main transaction. Within the main transaction, creates the file
  system directory, updates the Data Dictionary and deletes
  the previously added DDL_Log entry.
- If a crash occurs after the schema directory is created, recovery
  rolls back the incomplete transaction and deletes the directory.
- Switches to traditional/non-atomic way when executed as part of
  an upgrade.

Results:
--------------------------------------------------------------------
- Improves atom
```

### File: `include/my_sys.h`

**Changed lines:**
```diff
+extern bool my_rm_dir_w_symlink(const char *directory_path, bool send_error,
+                                bool send_intermediate_errors,
+                                bool &directory_deletion_failed);
```

### File: `mysql-test/r/atomic_create_schema.result`

**Changed lines:**
```diff
+call mtr.add_suppression("Attempting backtrace. You can use the following information to find out");
+call mtr.add_suppression("Assertion `0' failed");
+# Points to verify in this test
+# scenario-1. if crash happens just after the schema directory is created, recovery should delete the directory.
+# scenario-2. if crash happens happens after we insert ddl log but before the directory is created,
+#             we'll have ddl log committed but no directory yet. recovery should go-through in this case.
+#
+SET DEBUG = "+d,MAKE_SERVER_ABORT_AFTER_SCHEMA_DIR";
+CREATE SCHEMA DB1;
+# restart
+SET DEBUG = "-d,MAKE_SERVER_ABORT_AFTER_SCHEMA_DIR";
+CREATE SCHEMA DB1;
+DROP SCHEMA DB1;
+SET DEBUG = "+d,MAKE_SERVER_ABORT_BEFORE_SCHEMA_DIR";
+CREATE SCHEMA DB1;
+# restart
+SET DEBUG = "-d,MAKE_SERVER_ABORT_BEFORE_SCHEMA_DIR";
+CREATE SCHEMA DB1;
+DROP SCHEMA DB1;
```

### File: `mysql-test/r/atomic_drop_schema.result`

**Changed lines:**
```diff
+call mtr.add_suppression("Attempting backtrace. You can use the following information to find out");
+call mtr.add_suppression("Assertion `0' failed");
+# Points to verify in this test
+# scenario-1. if crash happens just before deleting the schema directory, recovery will delete the directory.
+# scenario-2. if crash happens happens after dropping 1/n tables, recovery should undo the transaction and
+#             both dd entry and ddl log table should be restored in their original state.
+# scenario-3. if schema has tables from non transactional engines, DROP SCHEMA should behave transactional way. 
+# scenario-1
+CREATE SCHEMA DB1;
+SET DEBUG = "+d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_NEW_WAY";
+DROP SCHEMA DB1;
+# restart
+SET DEBUG = "-d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_NEW_WAY";
+CREATE SCHEMA DB1;
+# scenario-2
+SET DEBUG = "+d,MAKE_SERVER_ABORT_AFTER_DROPPING_ONE_TABLE";
+CREATE TABLE DB1.T1 (C1 INT);
+CREATE TABLE DB1.T2 (C1 INT);
+DROP SCHEMA DB1;
+# restart
+SET DEBUG = "-d,MAKE_SERVER_ABORT_AFTER_DROPPING_ONE_TABLE";
+# scenario-3
+CREATE TABLE DB1.T3 (C1 INT) ENGINE=MyISAM;
+SET DEBUG = "+d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_OLD_WAY";
+DROP SCHEMA DB1;
+# restart
+SET DEBUG = "-d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_OLD_WAY";
+CREATE SCHEMA DB1;
+Got one of the listed errors
```

### File: `mysql-test/r/import.result`

**Changed lines:**
```diff
-Warning	3607	Problem while dropping database. Can't remove database directory (Error dropping database (can't rmdir './s1', errno: ## - ...). Please remove it manually.
+Warning	3607	Problem while dropping database. Can't remove database directory (Error dropping database (can't rmdir './s1/', errno: ## - ...). Please remove it manually.
```

### File: `mysql-test/r/schema.result`

**Changed lines:**
```diff
-Warning	3607	Problem while dropping database. Can't remove database directory (Error dropping database (can't rmdir './db1', errno: ## - ...). Please remove it manually.
+Warning	3607	Problem while dropping database. Can't remove database directory (Error dropping database (can't rmdir './db1/', errno: ## - ...). Please remove it manually.
```

### File: `mysql-test/r/schema_names.result`

**Changed lines:**
```diff
+CREATE SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhh`;
+DROP SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhh`;
+CREATE SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhhx`;
+ERROR 42000: Identifier name 'aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhhx' is too long
+CREATE SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱`;
+Warnings:
+Warning	1300	Cannot convert string '\xF0\xA0\x9C\xB1\xF0\xA0...' from utf8mb4 to utf8mb3
+DROP SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱`;
+Warnings:
+Warning	1300	Cannot convert string '\xF0\xA0\x9C\xB1\xF0\xA0...' from utf8mb4 to utf8mb3
+CREATE SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱a`;
+ERROR HY000: Can't get stat of './@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003f@003fa' (OS error)
```

### File: `mysql-test/suite/innodb/r/innodb_read_only.result`

**Changed lines:**
```diff
-ERROR HY000: Storage engine can't drop table 'WL6445.t1'
+ERROR HY000: Running in read-only mode
```

### File: `mysql-test/suite/innodb/t/innodb_read_only.test`

**Changed lines:**
```diff
+--error ER_READ_ONLY_MODE
```

### File: `mysql-test/t/atomic_create_schema.test`

**Changed lines:**
```diff
+call mtr.add_suppression("Attempting backtrace. You can use the following information to find out");
+call mtr.add_suppression("Assertion `0' failed");
+
+--echo # Points to verify in this test
+--echo # scenario-1. if crash happens just after the schema directory is created, recovery should delete the directory.
+--echo # scenario-2. if crash happens happens after we insert ddl log but before the directory is created,
+--echo #             we'll have ddl log committed but no directory yet. recovery should go-through in this case.
+--echo #
+
+--source include/have_debug.inc
+
+# to make server abort after the schema directory is created
+SET DEBUG = "+d,MAKE_SERVER_ABORT_AFTER_SCHEMA_DIR";
+
+--source include/expect_crash.inc
+--error 0,2002,2013
+CREATE SCHEMA DB1; 
+--source include/wait_until_disconnected.inc
+
+# restart
+--source include/start_mysqld.inc
+--source include/wait_until_connected_again.inc
+
+#deactivate the debug point
+SET DEBUG = "-d,MAKE_SERVER_ABORT_AFTER_SCHEMA_DIR";
+
+# verify if the database really got deleted.
+CREATE SCHEMA DB1; 
+DROP SCHEMA DB1;
+
+SET DEBUG = "+d,MAKE_SERVER_ABORT_BEFORE_SCHEMA_DIR";
+
+--source include/expect_crash.inc
+--error 0,2002,2013
+CREATE SCHEMA DB1;
+--source include/wait_until_disconnected.inc
+
+# restart
+--source include/start_mysqld.inc
+--source include/wait_until_connected_again.inc
+
+SET DEBUG = "-d,MAKE_SERVER_ABORT_BEFORE_SCHEMA_DIR";
+CREATE SCHEMA DB1;
+DROP SCHEMA DB1;
```

### File: `mysql-test/t/atomic_drop_schema.test`

**Changed lines:**
```diff
+call mtr.add_suppression("Attempting backtrace. You can use the following information to find out");
+call mtr.add_suppression("Assertion `0' failed");
+
+--echo # Points to verify in this test
+--echo # scenario-1. if crash happens just before deleting the schema directory, recovery will delete the directory.
+--echo # scenario-2. if crash happens happens after dropping 1/n tables, recovery should undo the transaction and
+--echo #             both dd entry and ddl log table should be restored in their original state.
+--echo # scenario-3. if schema has tables from non transactional engines, DROP SCHEMA should behave transactional way. 
+
+--source include/have_debug.inc
+
+--echo # scenario-1
+
+# crete the database
+CREATE SCHEMA DB1;
+
+# activate the debug point
+SET DEBUG = "+d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_NEW_WAY";
+
+# this is supposed to crash
+--source include/expect_crash.inc
+--error 0,2002,2013
+DROP SCHEMA DB1;
+--source include/wait_until_disconnected.inc
+
+# restart
+--source include/start_mysqld.inc
+--source include/wait_until_connected_again.inc
+
+# deactivate the debug point
+SET DEBUG = "-d,MAKE_SERVER_ABORT_BEFORE_DELETING_THE_SCHEMA_DIR_NEW_WAY";
+
+# verify if the database really got deleted.
+CREATE SCHEMA DB1;
+
+--echo # scenario-2
+
+SET DEBUG = "+d,MAKE_SERVER_ABORT_AFTER_DROPPING_ONE_TABLE";
+
+CREATE TABLE DB1.T1 (C1 INT);
+CREATE TABLE DB1.T2 (C1 INT);
+
+# this is supposed to crash
+--source include/expect_crash.inc
+--error 0,2002,2013
+DROP SCHEMA DB1;
+--source include/wait_until_disconnected.inc
+
+# restart
+--source include/start_mysqld.inc
... (truncated)
```

### File: `mysql-test/t/schema.test`

**Changed lines:**
```diff
+--disable_warnings ER_SCHEMA_DIR_MISSING,ER_DB_DROP_RMDIR2 ONCE
```

### File: `mysql-test/t/schema_names.test`

**Changed lines:**
```diff
+--source include/not_windows.inc
+#
+# Case-1: Single-Byte characters
+#
+
+# Max length for schema name is 64 characters. 
+CREATE SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhh`; 
+DROP SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhh`;
+
+--error ER_TOO_LONG_IDENT
+CREATE SCHEMA `aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhhx`;
+
+#
+# Case-2: Multi-Byte characters
+#
+
+# The utf8mb4 char '𠜱' expands to '@003f', and using 55 of them makes path 257 (255 + 2) chars long.
+CREATE SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱`; 
+DROP SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱`; 
+
+# An attempt to use more than 55 of such chars makes `stat` system call in UNIX-like systems to fail 
+# with `ENAMETOOLONG`. 
+--replace_regex /OS errno.*/OS error)/
+--error 13
+CREATE SCHEMA `𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱𠜱a`;
+
```

### File: `mysys/CMakeLists.txt`

**Changed lines:**
```diff
+  my_rm_dir_w_symlink.cc
```

### File: `mysys/my_rm_dir_w_symlink.cc`

**Changed lines:**
```diff
+/*
+   Copyright (c) 2024, Oracle and/or its affiliates.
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
+#ifdef _WIN32
+#include <direct.h>
+#endif
+
+#ifdef HAVE_UNISTD_H
+#include <unistd.h>
+#endif
+
+#include <errno.h>
+#include "m_string.h"
+#include "my_io.h"
+#include "my_sys.h"
+#include "my_thread_local.h"
+#include "mysql/psi/mysql_file.h"
+#include "mysql_com.h"
+
+#ifdef HAVE_PSI_INTERFACE
+extern PSI_file_key key_file_misc;
+#endif
+
+/**
+   Deletes the specified directory. In case of linux, if it is
+   symbolic link, it deletes the link first and then deletes
+   the original directory pointed by it.
+
+   @param[in]   directory_path            Path to the directory/symbolic link
... (truncated)
```

### File: `share/messages_to_error_log.txt`

**Changed lines:**
```diff
+ER_IB_DELETE_SCHEMA_DIR
+  eng "deleted the schema directory: %s"
+
+ER_IB_INSERT_DELETE_SCHEMA_DIRECTORY_DDL_LOG
+  eng "%s"
+
```

### File: `sql/dd/impl/bootstrap/bootstrap_ctx.h`

**Changed lines:**
```diff
+static constexpr uint SERVER_VERSION_90100 = 90100;
```

### File: `sql/handler.cc`

**Changed lines:**
```diff
+static bool log_ddl_drop_schema_handletron(THD *, plugin_ref plugin,
+                                           void *schema_name) {
+  handlerton *hton = plugin_data<handlerton *>(plugin);
+  if (hton->state == SHOW_OPTION_YES &&
+      (hton->log_ddl_drop_schema && hton->post_ddl && hton->is_dict_readonly)) {
+    if (hton->is_dict_readonly()) {
+      my_error(ER_READ_ONLY_MODE, MYF(0));
+      return true;
+    }
+    return hton->log_ddl_drop_schema(hton, static_cast<char *>(schema_name));
+  }
+  return false;
+}
+
+bool ha_log_ddl_drop_schema(const char *schema_name) {
+  return plugin_foreach(nullptr, log_ddl_drop_schema_handletron,
+                        MYSQL_STORAGE_ENGINE_PLUGIN,
+                        const_cast<char *>(schema_name));
+}
+
+static bool log_ddl_create_schema_handletron(THD *, plugin_ref plugin,
+                                             void *schema_name) {
+  handlerton *hton = plugin_data<handlerton *>(plugin);
+  if (hton->state == SHOW_OPTION_YES &&
+      (hton->log_ddl_create_schema && hton->post_ddl &&
+       hton->is_dict_readonly)) {
+    if (hton->is_dict_readonly()) {
+      my_error(ER_READ_ONLY_MODE, MYF(0));
+      return true;
+    }
+    return hton->log_ddl_create_schema(hton, static_cast<char *>(schema_name));
+  }
+  return false;
+}
+
+bool ha_log_ddl_create_schema(const char *schema_name) {
+  return plugin_foreach(nullptr, log_ddl_create_schema_handletron,
+                        MYSQL_STORAGE_ENGINE_PLUGIN,
+                        const_cast<char *>(schema_name));
+}
+
```

### File: `sql/handler.h`

**Changed lines:**
```diff
+typedef bool (*log_ddl_drop_schema_t)(handlerton *hton,
+                                      const char *schema_name);
+
+typedef bool (*log_ddl_create_schema_t)(handlerton *hton,
+                                        const char *schema_name);
+
+  log_ddl_drop_schema_t log_ddl_drop_schema;
+  log_ddl_create_schema_t log_ddl_create_schema;
+
+/**
+  Call "log_ddl_drop_schema" handletron for
+  storage engines who implement it.
+
+  @param schema_name name of the database to be dropped.
+  @retval false Succeed
+  @retval true Error
+*/
+bool ha_log_ddl_drop_schema(const char *schema_name);
+
+/**
+  Call "log_ddl_create_schema" handletron for
+  storage engines who implement it.
+
+  @param schema_name name of the database to be dropped.
+  @retval false Succeed
+  @retval true Error
+*/
+bool ha_log_ddl_create_schema(const char *schema_name);
+
```

### File: `sql/sql_db.cc`

**Changed lines:**
```diff
+#include "sql/dd/impl/bootstrap/bootstrap_ctx.h"  // dd::bootstrap::SERVER_VERSION_90100
+#include "sql/dd/impl/tables/dd_properties.h"  // dd::tables:DD_properties
+/**
+  Helps decide whether we should use DDL Logging for schema DDLs
+  (CREATE/DROP SCHEMA).
+
+  It helps us switch to traditional/non-atomic behaviour in the cases
+  where upgrade hasn't yet reached "point of no return".
+
+  This is done to address below scenario: During a database upgrade,
+  a crash might leave an incomplete log entry in the Log_DDL table.
+  If the user attempts to revert to the previous version of the
+  server, it won't recognize this leftover log, potentially
+  causing a crash.
+
+  @retval false we should not (during upgrade)
+  @retval true  we should use it (every other scenario)
+*/
+static bool use_ddl_log_for_schema_ddl() {
+  uint upgraded_server_version = 0;
+  bool exists = false;
+  if (dd::tables::DD_properties::instance().get(
+          current_thd, "MYSQLD_VERSION_UPGRADED", &upgraded_server_version,
+          &exists) ||
+      !exists)
+    return false;
+  return (upgraded_server_version >= dd::bootstrap::SERVER_VERSION_90100);
+}
+
+class Create_db_cleanup_handler {
+ private:
+  THD *m_thd;
+  const char *m_path;
+  bool *m_failed;
+  const bool m_log_ddl;
+  const bool m_schema_dir_exists;
+
+ public:
+  Create_db_cleanup_handler() = delete;
+  Create_db_cleanup_handler(THD *thd, const char *path, bool *failed,
+                            const bool log_ddl, const bool schema_dir_exists)
+      : m_thd(thd),
+        m_path(path),
+        m_failed(failed),
+        m_log_ddl(log_ddl),
+        m_schema_dir_exists(schema_dir_exists) {}
+  ~Create_db_cleanup_handler() {
+    if (*m_failed && !m_schema_dir_exists) {
+      /*
+        In case we reach here due to a failure (error while making dd
... (truncated)
```

### File: `sql/sql_table.cc`

**Changed lines:**
```diff
-    error = mysql_rm_table_no_locks(thd, tables, if_exists, drop_temporary,
-                                    false, &not_used, &post_ddl_htons,
-                                    &fk_invalidator, &safe_to_release_mdl);
+    error = mysql_rm_table_no_locks(
+        thd, tables, if_exists, drop_temporary, false, nullptr, false,
+        &not_used, &post_ddl_htons, &fk_invalidator, &safe_to_release_mdl);
+  @param  database_name     Name of the database. nullptr if drop_database is
+  false.
+  @param  should_drop_schema_ddl_log should we go ahead and call
+                                     "ha_log_ddl_drop_schema"?
+                             const char *database_name,
+                             const bool should_drop_schema_ddl_log,
+  /*
+    Go ahead only when all tables are from transactional engines.
+  */
+  if (drop_ctx.drop_database && !drop_ctx.has_base_non_atomic_tables() &&
+      should_drop_schema_ddl_log && ha_log_ddl_drop_schema(database_name))
+    return true;
+
+
+      /*
+        If DROP SCHEMA crashes here, recovery should rollback the
+        transaction, and schema should return to its Pre-DROP state.
+      */
+      DBUG_EXECUTE_IF("MAKE_SERVER_ABORT_AFTER_DROPPING_ONE_TABLE",
+                      DBUG_SUICIDE(););
+
```

### File: `sql/sql_table.h`

**Changed lines:**
```diff
+                             const char *database_name,
+                             const bool should_drop_schema_ddl_log,
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+/** Writes DELETE_SCHEMA_DIRECTORY_LOG for DROP SCHEMA
+ @param  hton  InnoDB handlerton
+ @param  schema_name name of the schema
+ @return bool  */
+static bool innobase_write_ddl_drop_schema(handlerton *hton,
+                                           const char *schema_name);
+
+/** Writes DELETE_SCHEMA_DIRECTORY_LOG for CREATE SCHEMA
+ @param  hton  InnoDB handlerton
+ @param  schema_name name of the schema
+ @return bool */
+static bool innobase_write_ddl_create_schema(handlerton *hton,
+                                             const char *schema_name);
+
+  innobase_hton->log_ddl_drop_schema = innobase_write_ddl_drop_schema;
+  innobase_hton->log_ddl_create_schema = innobase_write_ddl_create_schema;
+/** Writes DELETE_SCHEMA_DIRECTORY_LOG. This function is used in both CREATE
+ SCHEMA and DROP SCHEMA call flows.
+ @retval  false success
+ @retval  true  failure */
+static bool write_delete_schema_directory_log(
+    handlerton *hton,          /*!< in: handle to the InnoDB
+                               handlerton */
+    const char *schema_name,   /*!< in: name of the schema
+                               being dropped or created */
+    const bool is_drop_schema) /*!< in: is this operation
+                                DROP SCHEMA? */
+{
+  ut_ad(!srv_read_only_mode);
+
+  THD *thd = current_thd;
+  trx_t *trx = check_trx_exists(thd);
+  innobase_register_trx(hton, thd, trx);
+  trx_start_if_not_started(trx, true, UT_LOCATION_HERE);
+
+  /* FN_REFLEN represents the maximum length a full path-name can have.
+  In this case, it is the maximum posssible length of a directory path. */
+  char path[FN_REFLEN + 1];
+  bool was_truncated = false;
+  build_table_filename(path, sizeof(path) - 1, schema_name, "", nullptr, 0,
+                       &was_truncated);
+  if (was_truncated) {
+    my_error(ER_IDENT_CAUSES_TOO_LONG_PATH, MYF(0), sizeof(path) - 1, path);
+    return true;
+  }
+
+  const dberr_t err =
+      log_ddl->write_delete_schema_directory_log(trx, path, is_drop_schema);
+
+  if (err != DB_SUCCESS) {
... (truncated)
```

### File: `storage/innobase/include/log0ddl.h`

**Changed lines:**
```diff
+  /** For Atomic DROP/CREATE SCHEMA implementation */
+  DELETE_SCHEMA_DIRECTORY_LOG,
+
-  BIGGEST_LOG = ALTER_UNENCRYPT_TABLESPACE_LOG
+  BIGGEST_LOG = DELETE_SCHEMA_DIRECTORY_LOG
+  /** Write a DELETE_SCHEMA_DIRECTORY_LOG
+  @param[in,out]    trx                   transaction
+  @param[in]        schema_directory_path path to the database directory
+  @param[in]        is_drop_schema        is it DROP SCHEMA query
+  @return           DB_SUCCESS or error */
+  dberr_t write_delete_schema_directory_log(trx_t *trx,
+                                            const char *schema_directory_path,
+                                            const bool is_drop_schema);
+
+  /** Insert a DELETE_SCHEMA_DIRECTORY_LOG
+  @param[in,out]  trx                   transaction
+  @param[in]      id                    record id
+  @param[in]      thread_id             thread id
+  @param[in]      schema_directory_path path to the schema directory
+  @return         DB_SUCCESS or not */
+  dberr_t insert_delete_schema_directory_log(trx_t *trx, uint64_t id,
+                                             ulint thread_id,
+                                             const char *schema_directory_path);
+
+  /** Replay a DELETE_SCHEMA_DIRECTORY_LOG
+  @param  schema_directory_path path to the schema directory
+  @return DB_SUCCESS or not */
+  dberr_t replay_delete_schema_directory_log(const char *schema_directory_path);
+
```

### File: `storage/innobase/log/log0ddl.cc`

**Changed lines:**
```diff
+#include "my_sys.h"
+#include "mysqld.h"  //get_server_state
+
+    case Log_Type::DELETE_SCHEMA_DIRECTORY_LOG:
+      out << "DELETE SCHEMA DIRECTORY";
+      break;
+
+dberr_t Log_DDL::write_delete_schema_directory_log(
+    trx_t *trx, const char *schema_directory_path, const bool is_drop_schema) {
+  uint64_t id = next_id();
+  auto thread_id = thd_get_thread_id(trx->mysql_thd);
+
+  trx->ddl_operation = true;
+
+  if (is_drop_schema) {
+    /* Attach to the on-going transaction and insert the log */
+    return insert_delete_schema_directory_log(trx, id, thread_id,
+                                              schema_directory_path);
+  }
+
+  /* Create the new transaction, insert log and commit. */
+  dberr_t err;
+  err = insert_delete_schema_directory_log(nullptr, id, thread_id,
+                                           schema_directory_path);
+  if (err != DB_SUCCESS) {
+    return err;
+  }
+
+  /*
+    Delete the above committed log entry using the main transaction (
+    one thats's used to update the DD).
+
+    It'll be committed as part of the final commmit on SQL Layer.
+  */
+  err = delete_by_id(trx, id, false);
+  ut_ad(err == DB_SUCCESS);
+
+  return err;
+}
+
+dberr_t Log_DDL::insert_delete_schema_directory_log(
+    trx_t *trx, uint64_t id, ulint thread_id,
+    const char *schema_directory_path) {
+  const bool has_dd_trx = (trx != nullptr);
+
+  if (!has_dd_trx) {
+    trx = trx_allocate_for_background();
+    trx_start_internal(trx, UT_LOCATION_HERE);
+    trx->ddl_operation = true;
+  }
... (truncated)
```
