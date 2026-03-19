# Patch Context: MYSQL-GH-98c75179e72d

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/98c75179e72d34763ee1b9b8011da13aee9ad666

### Commit Message
```
[PATCH] Bug#30627292 NDB METADATA SYNC FAILS TO SYNC TABLES BELONGING
 TO DETECTED SCHEMA

Problem:
--------

The ndb_metadata_sync system variable is set by the user to trigger
synchronization of metadata between the DD of a MySQL server and NDB
Dictionary. It is designed to detect and synchronize mismatches in terms of
logfile groups, tablespaces, schemata, and tables.

When the user triggers a sync using the above variable, the change monitor
thread enters a phase of continuous detection submitting objects to the binlog
thread for synchronization. It eventually stalls itself when it determines
that there are no more mismatches and waits until the binlog thread has made
its way through the queue of objects to be synchronized. The ndb_metadata_sync
variable was flipped when all objects in the afore-mentioned queue were
processed.

One scenario involving the detection of schema not present in the DD but
currently being used in the NDB Dictionary sometimes led to the variable
being flipped before the tables belonging to the schema were successfully
synchronized. This is due to the fact that tables belonging to "detected"
schema can only be detected as mismatches themselves when the schema
is created in the DD of the MySQL server. The timing of this synchronization
by the binlog thread is asynchronous by design.

Fix:
----

The fix is to essentially delay the flipping of the ndb_metadata_sync
variable. After the first instance of all objects in the queue being
processed is detected, the change monitor thread embarks on at least one
more detection and synchronization cycle. These cycles are repeated until
it is ascertained that the entire queue has been processed for a second
time.

Change-Id: Ib2395f84c5516c003d57a2339591352b15ce3a2e
---
 .../ndb_ddl/metadata_immediate_sync.result    | 109 +++++++++++++++++
 .../ndb_ddl/metadata_immediate_sync.test      | 113 +++++++++++++++++-
 .../ndb/plugin/ndb_metadata_change_monitor.cc |  30 ++++-
 .../ndb/plugin/ndb_metadata_cha
```

### File: `mysql-test/suite/ndb_ddl/metadata_immediate_sync.result`

**Changed lines:**
```diff
+CREATE DATABASE db1;
+USE db1;
+CREATE TABLE t1_ndb (
+a INT PRIMARY KEY,
+b INT
+) ENGINE NDB;
+CREATE TABLE t2_ndb (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+) ENGINE NDB;
+CREATE DATABASE db2;
+USE db2;
+CREATE TABLE t1_ndb (
+a INT PRIMARY KEY,
+b INT
+) ENGINE NDB;
+CREATE TABLE t2_ndb (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+) ENGINE NDB;
+CREATE DATABASE db3;
+USE db3;
+CREATE TABLE t1_innodb (
+a INT PRIMARY KEY,
+b INT
+);
+CREATE TABLE t2_innodb (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+);
+CREATE DATABASE db4;
+USE db4;
+CREATE TABLE t1_ndb (
+a INT PRIMARY KEY,
+b INT
+) ENGINE NDB;
+CREATE TABLE t2_ndb (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+) ENGINE NDB;
+CREATE TABLE t1_innodb (
+a INT PRIMARY KEY,
+b INT
+);
+CREATE TABLE t2_innodb (
+a INT PRIMARY KEY,
+b VARCHAR(255)
+);
+DROP DATABASE db1;
+DROP DATABASE db4;
... (truncated)
```

### File: `mysql-test/suite/ndb_ddl/metadata_immediate_sync.test`

**Changed lines:**
```diff
-# Basic schema detection + synchronization test using
+# Case 1: Basic schema detection + synchronization test using
+
+#
+# Case 2: Automatic synchronization of schemata.
+# This is a duplicate of case 2 in the metadata_sync test
+# - Cause mismatch in terms of schema between NDB Dictionary and DD
+# - Check if the schema mismatch is detected
+# - Check if the schema mismatch is synchronized
+#
+
+# db1 - Only NDB tables
+CREATE DATABASE db1;
+USE db1;
+CREATE TABLE t1_ndb (
+  a INT PRIMARY KEY,
+  b INT
+) ENGINE NDB;
+CREATE TABLE t2_ndb (
+  a INT PRIMARY KEY,
+  b VARCHAR(255)
+) ENGINE NDB;
+
+# db2 - Only NDB tables
+CREATE DATABASE db2;
+USE db2;
+CREATE TABLE t1_ndb (
+  a INT PRIMARY KEY,
+  b INT
+) ENGINE NDB;
+CREATE TABLE t2_ndb (
+  a INT PRIMARY KEY,
+  b VARCHAR(255)
+) ENGINE NDB;
+
+# db3 - Only InnoDB tables
+CREATE DATABASE db3;
+USE db3;
+CREATE TABLE t1_innodb (
+  a INT PRIMARY KEY,
+  b INT
+);
+CREATE TABLE t2_innodb (
+  a INT PRIMARY KEY,
+  b VARCHAR(255)
+);
+
+# db4 - Both NDB and InnoDB tables
+CREATE DATABASE db4;
+USE db4;
... (truncated)
```

### File: `storage/ndb/plugin/ndb_metadata_change_monitor.cc`

**Changed lines:**
```diff
-    : Ndb_component("Metadata") {}
+    : Ndb_component("Metadata"), m_mark_sync_complete{false} {}
-        log_info("Metadata detection complete");
-        log_info("Metadata synchronization complete");
-        // Set ndb_metadata_sync to false to denote that all changes have been
-        // detected and synchronized
-        opt_ndb_metadata_sync = false;
+        if (!m_mark_sync_complete) {
+          // This is the first instance of the binlog thread having synchronized
+          // all changes submitted to it. However, the change monitor thread
+          // has been stalled for a while so we opt for at least one more
+          // detection and sync cycle to ensure that all changes are synced.
+          // This is particularly relevant to synchronization of schema objects
+          // since they have to be installed in DD for their tables to be
+          // detected. This synchronization is dependent on the load on the
+          // binlog thread so an additional detection and sync run after we know
+          // for a fact that such schemata have been installed could be useful.
+          //
+          // The below flag denotes that the we've already detected an instance
+          // of all objects having been synchronized and that ndb_metadata_sync
+          // can be flipped the next time we detect the same condition
+          m_mark_sync_complete = true;
+        } else {
+          log_info("Metadata synchronization complete");
+          // Set ndb_metadata_sync to false to denote that all changes have been
+          // detected and synchronized
+          opt_ndb_metadata_sync = false;
+          // Reset the flag to its default value
+          m_mark_sync_complete = false;
+        }
```

### File: `storage/ndb/plugin/ndb_metadata_change_monitor.h`

**Changed lines:**
```diff
+  bool m_mark_sync_complete;
```
