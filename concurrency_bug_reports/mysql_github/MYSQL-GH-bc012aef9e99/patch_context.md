# Patch Context: MYSQL-GH-bc012aef9e99

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bc012aef9e996b780c3b08a0b036dee7fc5c3bec

### Commit Message
```
[PATCH] WL#12172 Schema distribution synchronization of tablespaces
 and logfile groups

- Post push fix: Re-write the test to stop using the mysql.tablespaces
  and mysql.tablespace_files DD tables to check if the synchronization
  was successful. Instead, use normal DDL queries which are expected
  to fail in case the synchronization has succeeded

Change-Id: I3017784fcce0113828bac9561f26b3aac5630cb2
---
 .../r/ndb_dd_schema_synchronization.result    | 127 ++++++++----------
 .../ndb/t/ndb_dd_schema_synchronization.test  | 121 ++++++++++-------
 2 files changed, 128 insertions(+), 120 deletions(-)
```

### File: `mysql-test/suite/ndb/r/ndb_dd_schema_synchronization.result`

**Changed lines:**
```diff
+"MySQL Server 1"
-SELECT name, engine FROM mysql.tablespaces WHERE engine='ndbcluster';
-name	engine
-lg1	ndbcluster
-ts1	ndbcluster
-ts2	ndbcluster
-ts3	ndbcluster
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
-file_name
-lg1_undofile.dat
-ts1_datafile.dat
-ts2_datafile.dat
-ts3_datafile.dat
-SELECT name, engine from mysql.tablespaces WHERE engine='ndbcluster';
-name	engine
-lg1	ndbcluster
-ts1	ndbcluster
-ts2	ndbcluster
-ts3	ndbcluster
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
-file_name
-lg1_undofile.dat
-ts1_datafile.dat
-ts2_datafile.dat
-ts3_datafile.dat
-"server2 before shutdown"
-SELECT name, engine from mysql.tablespaces WHERE engine='ndbcluster';
-name	engine
-lg1	ndbcluster
-ts1	ndbcluster
-ts2	ndbcluster
-ts3	ndbcluster
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
-file_name
-lg1_undofile.dat
-ts1_datafile.dat
-ts2_datafile.dat
-ts3_datafile.dat
+CREATE LOGFILE GROUP lg1
+ADD UNDOFILE 'lg1_undofile.dat'
+  INITIAL_SIZE 1M
+UNDO_BUFFER_SIZE = 1M
+ENGINE=NDB;
+ERROR HY000: Failed to create LOGFILE GROUP
+CREATE TABLESPACE ts1
+ADD DATAFILE 'ts1_datafile.dat'
+  USE LOGFILE GROUP lg1
+INITIAL_SIZE 2M
+ENGINE NDB;
+ERROR HY000: Tablespace 'ts1' exists.
... (truncated)
```

### File: `mysql-test/suite/ndb/t/ndb_dd_schema_synchronization.test`

**Changed lines:**
```diff
+--echo "MySQL Server 1"
+
-SET SESSION debug= '+d,skip_dd_table_access_check';
-# Uncomment the below line (here and in other places) to look at se_private_data
-# which has id and version. It's something of interest in this test but unfortunately
-# non-deterministic
-# SELECT id, name, se_private_data, engine FROM mysql.tablespaces WHERE engine='ndbcluster';
-SELECT name, engine FROM mysql.tablespaces WHERE engine='ndbcluster';
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
-
+--exec $NDB_RESTORE -b $the_backup_id -n 1 -m $NDB_BACKUPS-$the_backup_id >> $NDB_TOOLS_OUTPUT
-SET SESSION debug= '+d,skip_dd_table_access_check';
-# SELECT id, name, se_private_data, engine from mysql.tablespaces WHERE engine='ndbcluster';
-SELECT name, engine from mysql.tablespaces WHERE engine='ndbcluster';
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
+# Check if the logfile group and tablespaces have been successfully synchronized.
+# We do this by trying to create them again which should fail
+--error ER_CREATE_FILEGROUP_FAILED
+CREATE LOGFILE GROUP lg1
+  ADD UNDOFILE 'lg1_undofile.dat'
+  INITIAL_SIZE 1M
+  UNDO_BUFFER_SIZE = 1M
+  ENGINE=NDB;
+
+--error ER_TABLESPACE_EXISTS
+CREATE TABLESPACE ts1
+  ADD DATAFILE 'ts1_datafile.dat'
+  USE LOGFILE GROUP lg1
+  INITIAL_SIZE 2M
+  ENGINE NDB;
+
+--error ER_TABLESPACE_EXISTS
+CREATE TABLESPACE ts2
+  ADD DATAFILE 'ts2_datafile.dat'
+  USE LOGFILE GROUP lg1
+  INITIAL_SIZE 2M
+  ENGINE NDB;
+
+--error ER_TABLESPACE_EXISTS
+CREATE TABLESPACE ts3
+  ADD DATAFILE 'ts3_datafile.dat'
+  USE LOGFILE GROUP lg1
+  INITIAL_SIZE 2M
+  ENGINE NDB;
-SET SESSION debug= '+d,skip_dd_table_access_check';
-# SELECT id, name, se_private_data, engine from mysql.tablespaces WHERE engine='ndbcluster';
-SELECT name, engine from mysql.tablespaces WHERE engine='ndbcluster';
-SELECT file_name FROM mysql.tablespace_files WHERE file_name LIKE '%dat';
-
-# SELECT id, name, se_private_data, engine from mysql.tablespaces WHERE engine='ndbcluster';
... (truncated)
```
