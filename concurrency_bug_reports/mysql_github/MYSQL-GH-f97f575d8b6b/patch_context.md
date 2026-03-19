# Patch Context: MYSQL-GH-f97f575d8b6b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f97f575d8b6b719b4fcc11a09b6b6ed7947c8a95

### Commit Message
```
[PATCH] Bug#29597249 TABLESPACE NOT SET IN DD::TABLE OBJECT DURING
 SYNCHRONIZATION

- Synchronization/discovery of tables with tablespaces i.e. disk data
  tables failed to set the tablespace name for the table in the DD
- Fix is to set the tablespace id for such tables during synchronization

Change-Id: Ida78f867eec6102bf1e42ddd241da6d194ae3c8f
---
 .../BACKUP-1-0.1.Data                         | Bin 0 -> 5632 bytes
 .../BACKUP-1-0.2.Data                         | Bin 0 -> 5632 bytes
 .../BACKUP-1.1.ctl                            | Bin 0 -> 4608 bytes
 .../BACKUP-1.1.log                            | Bin 0 -> 1024 bytes
 .../BACKUP-1.2.ctl                            | Bin 0 -> 4608 bytes
 .../BACKUP-1.2.log                            | Bin 0 -> 1024 bytes
 .../suite/ndb/r/ndb_dd_backuprestore.result   |   6 +-
 .../r/ndb_dd_schema_synchronization.result    |  56 ++++++++++++++++
 .../r/ndb_metadata_upgrade_advanced.result    |  27 ++++++++
 .../ndb/t/ndb_dd_schema_synchronization.test  |  63 ++++++++++++++++++
 .../ndb/t/ndb_metadata_upgrade_advanced.test  |  58 ++++++++++++++++
 sql/ha_ndbcluster.cc                          |  18 ++++-
 sql/ha_ndbcluster_binlog.cc                   |  27 +++++++-
 sql/ndb_dd_client.cc                          |  12 ++++
 sql/ndb_dd_client.h                           |   3 +-
 sql/ndb_ndbapi_util.cc                        |  26 ++++++++
 sql/ndb_ndbapi_util.h                         |  10 +++
 17 files changed, 299 insertions(+), 7 deletions(-)
 create mode 100644 mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.1.Data
 create mode 100644 mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.2.Data
 create mode 100644 mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.ctl
 create mode 100644 mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.log
 create mode 100644 mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.2.ctl

```

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.1.Data`

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1-0.2.Data`

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.ctl`

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.1.log`

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.2.ctl`

### File: `mysql-test/suite/ndb/backups/metadata_upgrade_disk_data_backup/BACKUP-1.2.log`

### File: `mysql-test/suite/ndb/r/ndb_dd_backuprestore.result`

**Changed lines:**
```diff
-) /*!50100 STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+) /*!50100 TABLESPACE `table_space1` STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
-) /*!50100 STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+) /*!50100 TABLESPACE `table_space2` STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
-) /*!50100 STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+) /*!50100 TABLESPACE `table_space2` STORAGE DISK */ ENGINE=ndbcluster AUTO_INCREMENT=251 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

### File: `mysql-test/suite/ndb/r/ndb_dd_schema_synchronization.result`

**Changed lines:**
```diff
+CREATE LOGFILE GROUP lg1
+ADD UNDOFILE 'lg1_undofile.dat'
+  INITIAL_SIZE 1M
+UNDO_BUFFER_SIZE = 1M
+ENGINE NDB;
+CREATE TABLESPACE ts1
+ADD DATAFILE 'ts1_datafile.dat'
+  USE LOGFILE GROUP lg1
+INITIAL_SIZE 2M
+ENGINE NDB;
+CREATE TABLE t1 (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+) ENGINE NDB
+TABLESPACE ts1
+STORAGE DISK;
+SHOW CREATE TABLE t1;
+Table	Create Table
+t1	CREATE TABLE `t1` (
+  `a` int(11) NOT NULL,
+  `b` varchar(255) DEFAULT NULL,
+  PRIMARY KEY (`a`)
+) /*!50100 TABLESPACE `ts1` STORAGE DISK */ ENGINE=ndbcluster DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+DROP TABLE t1;
+ALTER TABLESPACE ts1
+DROP DATAFILE 'ts1_datafile.dat';
+DROP TABLESPACE ts1;
+DROP LOGFILE GROUP lg1
+ENGINE NDB;
+# restart
+# restart
+SHOW CREATE TABLE t1;
+Table	Create Table
+t1	CREATE TABLE `t1` (
+  `a` int(11) NOT NULL,
+  `b` varchar(255) DEFAULT NULL,
+  PRIMARY KEY (`a`)
+) /*!50100 TABLESPACE `ts1` STORAGE DISK */ ENGINE=ndbcluster DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+SHOW CREATE TABLE t1;
+Table	Create Table
+t1	CREATE TABLE `t1` (
+  `a` int(11) NOT NULL,
+  `b` varchar(255) DEFAULT NULL,
+  PRIMARY KEY (`a`)
+) /*!50100 TABLESPACE `ts1` STORAGE DISK */ ENGINE=ndbcluster DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
+INSERT INTO t1 VALUES(1,'a');
+SELECT * FROM t1;
+a	b
+1	a
+ALTER TABLE t1 DROP COLUMN b;
... (truncated)
```

### File: `mysql-test/suite/ndb/r/ndb_metadata_upgrade_advanced.result`

**Changed lines:**
```diff
+Backup from 7.6 restored
+Restart server 1 to trigger schema synchronization
+# restart
+Restart server 2 to trigger schema synchronization
+# restart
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
+INSERT INTO t1 VALUES (2);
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
```

### File: `mysql-test/suite/ndb/t/ndb_dd_schema_synchronization.test`

**Changed lines:**
```diff
+#
+# Check if the tablespace id for disk data tables is set
+# during synchronization
+#
+
+CREATE LOGFILE GROUP lg1
+  ADD UNDOFILE 'lg1_undofile.dat'
+  INITIAL_SIZE 1M
+  UNDO_BUFFER_SIZE = 1M
+  ENGINE NDB;
+
+CREATE TABLESPACE ts1
+  ADD DATAFILE 'ts1_datafile.dat'
+  USE LOGFILE GROUP lg1
+  INITIAL_SIZE 2M
+  ENGINE NDB;
+
+CREATE TABLE t1 (
+  a INT PRIMARY KEY,
+  b VARCHAR(255)
+) ENGINE NDB
+  TABLESPACE ts1
+  STORAGE DISK;
+
+SHOW CREATE TABLE t1;
+
+# backup
+--disable_query_log
+--source include/ndb_backup.inc
+--enable_query_log
+
+DROP TABLE t1;
+
+ALTER TABLESPACE ts1
+  DROP DATAFILE 'ts1_datafile.dat';
+DROP TABLESPACE ts1;
+
+DROP LOGFILE GROUP lg1
+  ENGINE NDB;
+
+--exec $NDB_RESTORE -b $the_backup_id -n 1 -m $NDB_BACKUPS-$the_backup_id >> $NDB_TOOLS_OUTPUT
+
+let $mysqld_name=mysqld.1.1;
+--source include/restart_mysqld.inc
+--connection server2
+let $mysqld_name=mysqld.2.1;
+--source include/restart_mysqld.inc
+--connection server1
+
+SHOW CREATE TABLE t1;
... (truncated)
```

### File: `mysql-test/suite/ndb/t/ndb_metadata_upgrade_advanced.test`

**Changed lines:**
```diff
+#
+# Metadata upgrade of a disk data table
+#
+# The table structure is as follows:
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
+--exec $NDB_RESTORE -b 1 -n 1 -m -r --disable-indexes $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--exec $NDB_RESTORE -b 1 -n 2 -r $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--exec $NDB_RESTORE -b 1 -n 1 --rebuild-indexes $NDB_SAVED_BACKUPS/metadata_upgrade_disk_data_backup >> $NDB_TOOLS_OUTPUT
+--echo Backup from 7.6 restored
+
+--echo Restart server 1 to trigger schema synchronization
+let $mysqld_name=mysqld.1.1;
+--source include/restart_mysqld.inc
+connection server2;
+--echo Restart server 2 to trigger schema synchronization
+let $mysqld_name=mysqld.2.1;
+--source include/restart_mysqld.inc
+connection server1;
+
+# Check schema and then perform DML and DDL on the tables
+SHOW CREATE TABLE t1;
+--sorted_result
+SELECT * FROM t1;
+
+ALTER TABLE t1 DROP COLUMN b;
+INSERT INTO t1 VALUES (2);
+--sorted_result
+SELECT * FROM t1;
... (truncated)
```

### File: `sql/ha_ndbcluster.cc`

**Changed lines:**
```diff
+      const std::string tablespace_name =
+          ndb_table_tablespace_name(dict, ndbtab);
+      if (!tablespace_name.empty())
+      {
+        // Acquire IX MDL on tablespace
+        if (!dd_client.mdl_lock_tablespace(tablespace_name.c_str(), true))
+        {
+          thd_ndb->push_warning("Failed to discover table '%s' from NDB, could "
+                                "not acquire metadata lock on tablespace '%s'",
+                                name, tablespace_name.c_str());
+          ndbtab_g.invalidate();
+          free(unpacked_data);
+          DBUG_RETURN(1);
+        }
+      }
-                                   ndbtab->getPartitionCount(), false))
+                                   ndbtab->getPartitionCount(), tablespace_name,
+                                   false))
```

### File: `sql/ha_ndbcluster_binlog.cc`

**Changed lines:**
```diff
-
+  const std::string tablespace_name = ndb_table_tablespace_name(dict, tab);
+  if (!tablespace_name.empty())
+  {
+    // Acquire IX MDL on tablespace
+    if (!dd_client.mdl_lock_tablespace(tablespace_name.c_str(), true))
+    {
+      DBUG_RETURN(12);
+    }
+  }
+
-      tab->getPartitionCount(), force_overwrite,
+      tab->getPartitionCount(), tablespace_name, force_overwrite,
+    const std::string tablespace_name =
+        ndb_table_tablespace_name(ndb->getDictionary(), ndbtab);
+    if (!tablespace_name.empty())
+    {
+      // Acquire IX MDL on tablespace
+      if (!dd_client.mdl_lock_tablespace(tablespace_name.c_str(), true))
+      {
+        ndb_log_error("Couldn't acquire metadata lock on tablespace '%s'",
+                      tablespace_name.c_str());
+        DBUG_RETURN(false);
+      }
+    }
+
+                                 tablespace_name,
```

### File: `sql/ndb_dd_client.cc`

**Changed lines:**
```diff
+                             const std::string &tablespace_name,
+  // Set the tablespace id if applicable
+  if (!tablespace_name.empty())
+  {
+    dd::Object_id tablespace_id;
+    if (!lookup_tablespace_id(tablespace_name.c_str(), &tablespace_id))
+    {
+      return false;
+    }
+    ndb_dd_table_set_tablespace_id(install_table.get(), tablespace_id);
+  }
+
```

### File: `sql/ndb_dd_client.h`

**Changed lines:**
```diff
+#include <string>
-                     bool force_overwrite,
+                     const std::string &tablespace_name, bool force_overwrite,
```

### File: `sql/ndb_ndbapi_util.cc`

**Changed lines:**
```diff
+
+std::string
+ndb_table_tablespace_name(NdbDictionary::Dictionary *dict,
+                          const NdbDictionary::Table *ndbtab)
+{
+  // NOTE! The getTablespaceName() returns zero length string
+  // to indicate no tablespace
+  std::string tablespace_name = ndbtab->getTablespaceName();
+  if (tablespace_name.empty())
+  {
+    // Just the zero length name, no tablespace name
+    // Try and retrieve it using the id as a fallback mechanism
+    Uint32 tablespace_id;
+    if (ndbtab->getTablespace(&tablespace_id))
+    {
+      const NdbDictionary::Tablespace ts = dict->getTablespace(tablespace_id);
+      if (!ndb_dict_check_NDB_error(dict))
+      {
+        tablespace_name = ts.getName();
+      }
+    }
+  }
+  return tablespace_name;
+}
+
+
```

### File: `sql/ndb_ndbapi_util.h`

**Changed lines:**
```diff
+/**
+ * @brief Return the tablespace name of an NDB table
+ * @param dict    NDB Dictionary
+ * @param ndbtab  NDB Table object
+ * @return tablespace name if table has tablespace, empty string if not
+ */
+std::string ndb_table_tablespace_name(NdbDictionary::Dictionary *dict,
+                                      const NdbDictionary::Table *ndbtab);
+
+
```
