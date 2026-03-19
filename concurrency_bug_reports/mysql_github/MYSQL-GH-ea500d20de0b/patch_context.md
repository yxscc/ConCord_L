# Patch Context: MYSQL-GH-ea500d20de0b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/ea500d20de0b053b481ea208b5be31c4fcd702de

### Commit Message
```
[PATCH] Bug#20988291 XA+MTS: SQL_THREAD FAILS WITH ER1756 'ERROR
 WRITING SLAVE WORKER CONFIGURATION'

The reported in the bug error occurs at XA PREPARE handling by the
parallel slave applier. Its reason is quite similar to one of Bug #21618727
and is in that the prepared XA transaction state does not allow to add up
any new statement to the transaction.
This time the statement attempts to update 'mysql.slave_worker_info'.

Notice that the bug does **not** happen in the single-threaded applier because
of System_table_access::open_table() is invoked from Log_event::update_pos()
**after** the XA transaction gets prepared. At the end of XA-prepare the slave
applier always reset the transaction state to NOTR (non-existing transaction),
so the system table updating is permitted.

**Fixed** with shifting commit_positions() invocation to after do_commit(),
which effectively reproduces the STS execution pattern.

**Note**
Remaining crash-safety issues, like a crash in between do_commit() and
flush_info(), are to be covered by a separate BUG20672719.
---
 .../r/rpl_xa_survive_disconnect_table.result  | 224 ++++++++++++++++++
 .../rpl_xa_survive_disconnect_table-slave.opt |   1 +
 .../t/rpl_xa_survive_disconnect_table.test    |   9 +
 sql/log_event.cc                              |  28 ++-
 4 files changed, 258 insertions(+), 4 deletions(-)
 create mode 100644 mysql-test/suite/rpl/r/rpl_xa_survive_disconnect_table.result
 create mode 100644 mysql-test/suite/rpl/t/rpl_xa_survive_disconnect_table-slave.opt
 create mode 100644 mysql-test/suite/rpl/t/rpl_xa_survive_disconnect_table.test
```

### File: `mysql-test/suite/rpl/r/rpl_xa_survive_disconnect_table.result`

**Changed lines:**
```diff
+include/master-slave.inc
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the master info repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START SLAVE; see the 'START SLAVE Syntax' in the MySQL Manual for more information.
+[connection master]
+call mtr.add_suppression("Found 2 prepared XA transactions");
+CREATE VIEW v_processlist  as SELECT * FROM performance_schema.threads where type = 'FOREGROUND';
+CREATE DATABASE d1;
+CREATE DATABASE d2;
+CREATE TABLE d1.t (a INT) ENGINE=innodb;
+CREATE TABLE d2.t (a INT) ENGINE=innodb;
+SET @@session.binlog_format= statement;
+XA START '1-stmt';
+INSERT INTO d1.t VALUES (1);
+XA END '1-stmt';
+XA PREPARE '1-stmt';
+SET @@session.binlog_format= row;
+XA START '1-row';
+INSERT INTO d2.t VALUES (1);
+XA END '1-row';
+XA PREPARE '1-row';
+XA START '2';
+INSERT INTO d1.t VALUES (2);
+XA END '2';
+XA PREPARE '2';
+XA COMMIT '2';
+XA COMMIT '1-row';
+XA COMMIT '1-stmt';
+include/show_binlog_events.inc
+Log_name	Pos	Event_type	Server_id	End_log_pos	Info
+master-bin.000001	#	Query	#	#	BEGIN
+master-bin.000001	#	Query	#	#	use `mtr`; INSERT INTO test_suppressions (pattern) VALUES ( NAME_CONST('pattern',_latin1'Found 2 prepared XA transactions' COLLATE 'latin1_swedish_ci'))
+master-bin.000001	#	Query	#	#	COMMIT
+master-bin.000001	#	Query	#	#	use `test`; CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_processlist` AS SELECT * FROM performance_schema.threads where type = 'FOREGROUND'
+master-bin.000001	#	Query	#	#	CREATE DATABASE d1
+master-bin.000001	#	Query	#	#	CREATE DATABASE d2
+master-bin.000001	#	Query	#	#	use `test`; CREATE TABLE d1.t (a INT) ENGINE=innodb
+master-bin.000001	#	Query	#	#	use `test`; CREATE TABLE d2.t (a INT) ENGINE=innodb
+master-bin.000001	#	Query	#	#	XA START X'312d73746d74',X'',1
+master-bin.000001	#	Query	#	#	use `test`; INSERT INTO d1.t VALUES (1)
+master-bin.000001	#	Query	#	#	XA END X'312d73746d74',X'',1
+master-bin.000001	#	XA_prepare	#	#	XA PREPARE X'312d73746d74',X'',1
+master-bin.000001	#	Query	#	#	XA START X'312d726f77',X'',1
+master-bin.000001	#	Table_map	#	#	table_id: # (d2.t)
+master-bin.000001	#	Write_rows	#	#	table_id: # flags: STMT_END_F
+master-bin.000001	#	Query	#	#	XA END X'312d726f77',X'',1
+master-bin.000001	#	XA_prepare	#	#	XA PREPARE X'312d726f77',X'',1
+master-bin.000001	#	Query	#	#	XA START X'32',X'',1
+master-bin.000001	#	Query	#	#	use `test`; INSERT INTO d1.t VALUES (2)
+master-bin.000001	#	Query	#	#	XA END X'32',X'',1
... (truncated)
```

### File: `mysql-test/suite/rpl/t/rpl_xa_survive_disconnect_table-slave.opt`

**Changed lines:**
```diff
+--relay-log-info-repository=table --sync-relay-log-info=1
```

### File: `mysql-test/suite/rpl/t/rpl_xa_survive_disconnect_table.test`

**Changed lines:**
```diff
+# ==== Purpose ====
+# 'rpl_xa_survive_disconnect_table' verifies the same properties as the sourced file
+# in condition of the relay-log-info repository is TABLE and flush relay log to disk as
+# agressive as one.
+# Specifically the test proves once running this test case with MTS
+# configuration: Bug #20988291 XA+MTS: SQL_THREAD FAILS WITH ER1756
+# 'ERROR WRITING SLAVE WORKER CONFIGURATION' is fixed.
+
+--source ./rpl_xa_survive_disconnect.test
```

### File: `sql/log_event.cc`

**Changed lines:**
```diff
+  bool skipped_commit_pos= true;
+
-  if ((error= w->commit_positions(this, ptr_group,
-                                  w->c_rli->is_transactional())))
-    goto err;
+  if (!thd->get_transaction()->xid_state()->check_in_xa(false) &&
+      w->is_transactional())
+  {
+    /*
+      Regular (not XA) transaction updates the transactional info table
+      along with the main transaction. Otherwise, the local flag turned
+      and given its value the info table is updated after do_commit.
+      todo: the flag won't be need upon the full xa crash-safety bug76233
+            gets fixed.
+    */
+    skipped_commit_pos= false;
+    if ((error= w->commit_positions(this, ptr_group,
+                                    w->is_transactional())))
+      goto err;
+  }
-    w->rollback_positions(ptr_group);
+  {
+    if (!skipped_commit_pos)
+      w->rollback_positions(ptr_group);
+  }
+  else if (skipped_commit_pos)
+    error= w->commit_positions(this, ptr_group,
+                               w->is_transactional());
```
