# Patch Context: MYSQL-GH-29a34008ad12

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/29a34008ad12ccb7199c8cd265195ab224a3877d

### Commit Message
```
[PATCH] Bug#37635908 Relay Log Sanitizer may cause PITR to become
 stuck

Problem
-------

It was observed that relay log sanitizer checks transaction
boundaries before start point of sanitization is established
which leads to incorrect setting of the start point of
sanitization and incorrect setting of transaction boundaries.
This may lead to marking a valid relay log file as malformed
and if any of the previous relay log files is considered as
valid, cause the relay log sanitizer to remove the
valid relay log files marked as malformed in case any of
the previous relay log files is considered as valid
by the relay log sanitizer.

Analysis / Root-cause analysis
------------------------------

The relay log sanitizer scans the relay log index file backwards.
Each of the relay log files is then scanned forwards.
Since one transaction may span multiple relay log files,
when starting analysis of one file, the relay log sanitizer does
not know whether its current position is inside or outside
a transaction boundary. Therefore, we establish a starting
point for the sanitization process, where we are certain
that the sanitizer is outside a transaction boundary.
This start point is either the source's relay log rotation
event or the end of a transaction:
- a "COMMIT" query
- a "ROLLBACK" query
- an "XA ROLLBACK..." query
- an "XA COMMIT..." query
- an Xid event
- an atomic DDL query

From this start point, the relay log sanitizer seeks out the
last, possibly truncated transaction. However, a flaw has been
discovered in the sanitizer's logic: it fails to bypass transaction
boundary parsing until the starting point is reached. This oversight
can lead to incorrectly flagging a valid relay log file as malformed,
prompting the sanitizer to delete it. As a result, if a process
awaits the application of the relay log while the receiver thread is
disconnected, it may become stuck due to the removal of the valid
file. Notably, this issue affects only relay log sanitization;
binary l
```

### File: `mysql-test/common/rpl/rpl_sanitizer_trx_boundaries.test`

**Changed lines:**
```diff
+# ==== PURPOSE ====
+#
+# This test validates that relay log sanitizer correctly parses transaction
+# boundaries and replica is able to synchronize with the source's GTID
+# executed
+#
+# ==== IMPLEMENTATION ====
+#
+# This test
+#
+# T1.
+#     Test steps:
+#
+#     1. On server_1: Generate transaction. Rotate binary log file and run
+#        the input query
+#     2. Copy generated binlog into the server_2 data directory
+#     3. Create channel to replicate from binary logs
+#     4. Wait for expected gtid set on server_2
+#     5. Clean up
+#
+#     Test pass conditions:
+#
+#     - Applier applies binlog files without errors (GTID executed set matches
+#       expected GTID set)
+
+--echo
+--echo #
+--echo # STAGE: Test query : $test_query
+--echo #
+--echo
+
+--echo
+--echo # a) On server_1: generate two transactions. Spread them between
+--echo #    different binary log files.
+--echo
+
+CREATE TABLE t (a INT);
+INSERT INTO t VALUES (NULL), (NULL), (NULL);
+FLUSH BINARY LOGS;
+--eval $test_query
+
+--source include/rpl/save_server_position.inc
+
+--echo
+--echo # b) Copy generated binlog into the server_2 data directory
+--echo
+
+--copy_file $server_1_datadir/master-bin.000001 $server_2_datadir/slave-relay-bin-ch.000001
+--copy_file $server_1_datadir/master-bin.000002 $server_2_datadir/slave-relay-bin-ch.000002
+--copy_file $server_1_datadir/master-bin.index $server_2_datadir/slave-relay-bin-ch.index
... (truncated)
```

### File: `mysql-test/suite/rpl_gtid/r/rpl_gtid_sanitizer_trx_boundaries.result`

**Changed lines:**
```diff
+include/rpl/init.inc [topology=none]
+
+#
+# STAGE: Test query : INSERT INTO t VALUES (NULL), (NULL), (NULL)
+#
+
+
+# a) On server_1: generate two transactions. Spread them between
+#    different binary log files.
+
+CREATE TABLE t (a INT);
+INSERT INTO t VALUES (NULL), (NULL), (NULL);
+FLUSH BINARY LOGS;
+INSERT INTO t VALUES (NULL), (NULL), (NULL);
+include/rpl/save_server_position.inc
+
+# b) Copy generated binlog into the server_2 data directory
+
+
+# c) Create channel to replicate from binary logs
+
+[connection server_2]
+CHANGE REPLICATION SOURCE TO RELAY_LOG_FILE='slave-relay-bin-ch.000001', RELAY_LOG_POS=4, SOURCE_HOST='dummy', SOURCE_USER='root' FOR CHANNEL 'ch';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+START REPLICA SQL_THREAD FOR CHANNEL 'ch';
+
+# d) Wait for expected gtid set on server_2
+
+include/rpl/sync_with_saved.inc
+
+# e) Clean up
+
+include/rpl/stop_replica.inc [FOR CHANNEL 'ch']
+RESET REPLICA ALL FOR CHANNEL 'ch';
+RESET BINARY LOGS AND GTIDS;
+DROP TABLE IF EXISTS t;
+[connection server_1]
+RESET BINARY LOGS AND GTIDS;
+DROP TABLE IF EXISTS t;
+
+#
+# STAGE: Test query : DROP TABLE t
+#
+
+
+# a) On server_1: generate two transactions. Spread them between
+#    different binary log files.
+
... (truncated)
```

### File: `mysql-test/suite/rpl_gtid/t/rpl_gtid_sanitizer_trx_boundaries.test`

**Changed lines:**
```diff
+# ==== PURPOSE ====
+#
+# This test checks whether transaction boundaries are correctly identified
+# during the relay log sanitization.
+#
+# ==== IMPLEMENTATION ====
+#
+# To check that transaction boundaries are correctly identified during the
+# relay log sanitization, we create an asynchronous channel that
+# applies prepared logs.
+#
+# T1.
+#     Test steps:
+#
+#     For each of the following cases, test that PITR is able to finish
+#     recovery (sanitizer does not remove the analyzed logs):
+#
+#     1. Stage: Run log sanitizer on relay log containing XID event
+#     2. Stage: Run log sanitizer on relay log containing atomic DDL
+#     3. Stage: Run log sanitizer on relay log containing COMMIT QUERY
+#     4. Stage: Run log sanitizer on relay log containing XA transaction
+#
+#     Test pass conditions:
+#
+#     - Applier applies binlog files without errors (GTID executed set matches
+#       expected GTID set, sanitizer does not remove the log)
+#
+# ==== REFERENCES ====
+#
+# Bug#37635908 Relay Log Sanitizer may cause PITR to become stuck
+#
+
+# This test does not depend on binlog format
+--source include/have_binlog_format_row.inc
+
+--let $rpl_server_count= 2
+--let $rpl_topology= none
+--source include/rpl/init.inc
+
+--let $test_query = INSERT INTO t VALUES (NULL), (NULL), (NULL)
+--source common/rpl/rpl_sanitizer_trx_boundaries.test
+
+--let $test_query = DROP TABLE t
+--source common/rpl/rpl_sanitizer_trx_boundaries.test
+
+--let $test_query = BEGIN; INSERT INTO t VALUES (NULL), (NULL), (NULL); COMMIT
+--source common/rpl/rpl_sanitizer_trx_boundaries.test
+
+--let $test_query = XA START 'a'; INSERT INTO t VALUES (NULL); XA END 'a'; XA PREPARE 'a'; XA COMMIT 'a';
+--source common/rpl/rpl_sanitizer_trx_boundaries.test
... (truncated)
```

### File: `sql/binlog/log_sanitizer.cc`

**Changed lines:**
```diff
-    if (is_atomic_ddl_event(&ev)) {
+    if (is_atomic_ddl_event(&ev) || query == "COMMIT" || query == "ROLLBACK" ||
+        query.find("XA COMMIT") == 0 || query.find("XA ROLLBACK") == 0) {
-    } else if (query != "BEGIN" && query.find("XA START") != 0) {
-      m_validation_started = true;
-      return;
+    return;
-  if (!m_validation_started) m_validation_started = true;
+  if (!m_validation_started) {
+    m_validation_started = true;
+    m_in_transaction = true;
+  }
+  if (m_skip_prepared_xids) return;
+
```

### File: `sql/binlog/log_sanitizer.h`

**Changed lines:**
```diff
+  /// During binary log recovery, we check XIDs, however, during relay log
+  /// sanitization we need to skip adding of external XIDs. Relay log recovery
+  /// iterates over relay log backwards, therefore, when XA transaction
+  /// spans over separate relay log files, we may firstly encounter "XA COMMIT"
+  /// and later on "XA PREPARE".
+  bool m_skip_prepared_xids{false};
+
```

### File: `sql/binlog/log_sanitizer_impl.hpp`

**Changed lines:**
```diff
+  this->m_skip_prepared_xids = true;
+    this->m_in_transaction = false;
```
