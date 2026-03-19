# Patch Context: MYSQL-GH-b52079e9e2f6

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b52079e9e2f636fd8a28188a4dc7289492342f0d

### Commit Message
```
[PATCH] Bug#29603018 TABLESPACE DOES NOT EXIST DURING UPGRADE

Problem:
--------

The original issue i.e. the failing upgrade was fixed under
Bug#30113440 5.7 -> 8.0 INPLACE UPGRADE INCLUDING NDB TABLES FAILS.
However, there still existed a possibility of the same scenario
occurring where the tablespace wasn't created successfully in DD
during schema synchronization. This in turn resulted in the
subsequent synchronization of the disk data table failing

Fix:
----

While synchronizing disk data tables present in NDB Dictionary and
not in DD, the presence of the tablespace in DD is checked. If the
tablespace is missing, an attempt is made to install it in DD (in
effect a retry of the previously unsuccessful tablespace
synchronization) before the table is installed.

Note that this fix changes the behaviour for both "regular" disk
data table metadata synchronization as well as ones involving
metadata upgrade

Change-Id: Iee2f3199840d6a32c1a420b0d0ede1ed35a376ba
---
 .../ndb_schema_sync_missing_tablespace.result | 108 +++++++++++++
 .../t/ndb_schema_sync_missing_tablespace.cnf  |   5 +
 .../t/ndb_schema_sync_missing_tablespace.test | 146 ++++++++++++++++++
 storage/ndb/plugin/ha_ndbcluster_binlog.cc    |  74 +++++++--
 storage/ndb/plugin/ndb_dd_client.cc           |   4 -
 5 files changed, 322 insertions(+), 15 deletions(-)
 create mode 100644 mysql-test/suite/ndb/r/ndb_schema_sync_missing_tablespace.result
 create mode 100644 mysql-test/suite/ndb/t/ndb_schema_sync_missing_tablespace.cnf
 create mode 100644 mysql-test/suite/ndb/t/ndb_schema_sync_missing_tablespace.test
```

### File: `mysql-test/suite/ndb/r/ndb_schema_sync_missing_tablespace.result`

**Changed lines:**
```diff
+Backup from 7.6 restored
+Restart server 1 to trigger schema synchronization
+# restart: --debug=d,ndb_install_tablespace_fail
+Restart server 2 to trigger schema synchronization
+# restart: --debug=d,ndb_install_tablespace_fail
+SHOW TABLES;
+Tables_in_test
+t1
+SHOW CREATE TABLE t1;
+Table	Create Table
+t1	CREATE TABLE `t1` (
+  `a` int(11) NOT NULL,
+  `b` varchar(255) DEFAULT NULL,
+  PRIMARY KEY (`a`)
+) /*!50100 TABLESPACE `ts1` STORAGE DISK */ ENGINE=ndbcluster DEFAULT CHARSET=latin1
+SELECT * FROM t1;
+a	b
+1	Sad Cypress
+SHOW TABLES;
+Tables_in_test
+t1
+SHOW CREATE TABLE t1;
+Table	Create Table
+t1	CREATE TABLE `t1` (
+  `a` int(11) NOT NULL,
+  `b` varchar(255) DEFAULT NULL,
+  PRIMARY KEY (`a`)
+) /*!50100 TABLESPACE `ts1` STORAGE DISK */ ENGINE=ndbcluster DEFAULT CHARSET=latin1
+SELECT * FROM t1;
+a	b
+1	Sad Cypress
+ALTER TABLE t1 DROP COLUMN b;
+INSERT INTO t1 VALUES(2);
+SELECT * FROM t1;
+a
+1
+2
+DROP TABLE t1;
+ALTER TABLESPACE ts1
+DROP DATAFILE 'ts1_datafile.dat';
+DROP TABLESPACE ts1;
+DROP LOGFILE GROUP lg1
+ENGINE NDB;
+CREATE LOGFILE GROUP lg1
+ADD UNDOFILE 'lg1_undofile.dat'
+  INITIAL_SIZE 1M
+UNDO_BUFFER_SIZE = 1M
+ENGINE NDB;
+CREATE TABLESPACE ts1
+ADD DATAFILE 'ts1_datafile.dat'
... (truncated)
```

### File: `mysql-test/suite/ndb/t/ndb_schema_sync_missing_tablespace.cnf`

**Changed lines:**
```diff
+!include suite/ndb/my.cnf
+
+[mysqld]
+# Turn off auto sync so it doesn't interfere with the test
+ndb_metadata_check = false
```

### File: `mysql-test/suite/ndb/t/ndb_schema_sync_missing_tablespace.test`

**Changed lines:**
```diff
+--source include/have_debug.inc
+--source include/have_multi_ndb.inc
+--source suite/ndb/include/backup_restore_setup.inc
+
+#
+# Test metadata upgrade of a disk data table when the tablespace
+# doesn't exist in DD. The 7.6 backup used for testing is:
+#
+# CREATE LOGFILE GROUP lg1
+#   ADD UNDOFILE 'lg1_undofile.dat'
+#   INITIAL_SIZE 1M
+#   UNDO_BUFFER_SIZE = 1M
+#   ENGINE NDB;
+#
+# CREATE TABLESPACE ts1
+#   ADD DATAFILE 'ts1_datafile.dat'
+#   USE LOGFILE GROUP lg1
+#   INITIAL_SIZE 2M
+#   ENGINE NDB;
+#
+# CREATE TABLE t1 (
+#   a INT PRIMARY KEY,
+#   b VARCHAR(255)
+# ) ENGINE NDB
+#   TABLESPACE ts1
+#   STORAGE DISK;
+#
+# INSERT INTO t1 VALUES (1,'Sad Cypress');
+#
+
+# Case 1: Test that the metadata upgrade of the table installs the
+# missing tablespace automatically during schema synchronization
+
+--exec $NDB_RESTORE -b 1 -n 1 -m -r --disable-indexes $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--exec $NDB_RESTORE -b 1 -n 2 -r $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--exec $NDB_RESTORE -b 1 -n 1 --rebuild-indexes $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--echo Backup from 7.6 restored
+
+--echo Restart server 1 to trigger schema synchronization
+--disable_query_log ONCE
+CALL mtr.add_suppression("Failed to synchronize tablespace");
+--let $mysqld_name=mysqld.1.1
+--let $restart_parameters="restart: --debug=d,ndb_install_tablespace_fail"
+--source include/restart_mysqld.inc
+--connection server2
+--disable_query_log ONCE
+CALL mtr.add_suppression("Failed to synchronize tablespace");
+--echo Restart server 2 to trigger schema synchronization
+--let $mysqld_name=mysqld.2.1
+--source include/restart_mysqld.inc
... (truncated)
```

### File: `storage/ndb/plugin/ha_ndbcluster_binlog.cc`

**Changed lines:**
```diff
-    ndb_log_error("Failed to acquire MDL lock on table '%s.%s'", schema_name,
+    ndb_log_error("Failed to acquire MDL on table '%s.%s'", schema_name,
-
-  // Acquire MDL lock on table
-  if (!dd_client.mdl_lock_table(schema_name, table_name)) {
-    ndb_log_error("Failed to acquire MDL lock for table '%s.%s'", schema_name,
-                  table_name);
-    return false;
-  }
-
+    NdbDictionary::Dictionary *dict = ndb->getDictionary();
+    const std::string tablespace_name = ndb_table_tablespace_name(dict, ndbtab);
+    if (!tablespace_name.empty()) {
+      // This is a disk data table. Before the table is installed, we check if
+      // the tablespace exists in DD since it's possible that the tablespace
+      // wasn't successfully installed during the tablespace synchronization
+      // step. We try and deal with such scenarios by attempting to install the
+      // missing tablespace or erroring out should the installation fail once
+      // again
+      Ndb_dd_client dd_client(thd);
+      if (!dd_client.mdl_lock_tablespace(tablespace_name.c_str(), true)) {
+        ndb_log_error("Failed to acquire MDL on tablespace '%s'",
+                      tablespace_name.c_str());
+        return false;
+      }
+      bool exists_in_DD;
+      if (!dd_client.tablespace_exists(tablespace_name.c_str(), exists_in_DD)) {
+        ndb_log_info("Failed to determine if tablespace '%s' was present in DD",
+                     tablespace_name.c_str());
+        return false;
+      }
+      if (!exists_in_DD) {
+        ndb_log_info("Tablespace '%s' does not exist in DD, installing..",
+                     tablespace_name.c_str());
+        if (!dd_client.mdl_lock_tablespace_exclusive(tablespace_name.c_str())) {
+          ndb_log_error("Failed to acquire MDL on tablespace '%s'",
+                        tablespace_name.c_str());
+          return false;
+        }
+        std::vector<std::string> datafile_names;
+        if (!ndb_get_datafile_names(dict, tablespace_name, &datafile_names)) {
+          ndb_log_error(
+              "Failed to get datafiles assigned to tablespace '%s' from NDB",
+              tablespace_name.c_str());
+          return false;
+        }
+        int ndb_id, ndb_version;
+        if (!ndb_get_tablespace_id_and_version(dict, tablespace_name, ndb_id,
+                                               ndb_version)) {
+          ndb_log_error(
... (truncated)
```

### File: `storage/ndb/plugin/ndb_dd_client.cc`

**Changed lines:**
```diff
-    if (!mdl_locks_acquire_exclusive(schema_name, table_name)) {
-      return false;
-    }
-
```
