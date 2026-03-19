# Patch Context: MYSQL-GH-e1a5f770f2fd

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e1a5f770f2fd3774a7c2de910b432d04e91aaf11

### Commit Message
```
[PATCH] Bug#35064211: Transaction_monitor_thread::start can stay
 waiting for the thread to start

Problem:
When the Transaction_monitor_thread is created, the thread that requested for
the creation waits until Transaction_monitor_thread starts running.
However upon running, the Transaction_monitor_thread thread does not unlock the
mutex causing the creator of a thread to wait for a long time to read the thread
running status.

Analysis:
Checked and observed all other threads on running unlocks the mutex.
In Transaction_monitor_thread the lock was never released post setting the
status of the thread as running.

Fix:
Code has benn improved to unlock the mutex upon thread creation after setting
the status of the thread as being running. The scope of the lock has been
reduced.

Change-Id: I07f961346b99a740c76b1e315850921a2f4fcdb8
---
 ...timeout_begin_transactions_rollback.result | 24 ++++++++---
 ...y_timeout_begin_transactions_rollback.test | 40 ++++++++++++++++---
 .../group_actions_transaction_controller.cc   | 10 ++++-
 3 files changed, 62 insertions(+), 12 deletions(-)
```

### File: `mysql-test/suite/group_replication/r/gr_switch_primary_timeout_begin_transactions_rollback.result`

**Changed lines:**
```diff
+[connection server_1]
+SET @@GLOBAL.DEBUG= '+d,group_replication_before_commit_hook_wait';
+INSERT INTO t1 values(0);;
+[connection server1]
+SET DEBUG_SYNC= "now WAIT_FOR signal.group_replication_before_commit_hook_wait_reached";
+SET @@GLOBAL.DEBUG= '-d,group_replication_before_commit_hook_wait';
-SET @@GLOBAL.DEBUG= '+d,group_replication_block_primary_action_validation';
-1
+0
-[connection server_2]
-SET DEBUG_SYNC= "now SIGNAL signal.primary_action_continue";
+[connection server1]
+SET DEBUG_SYNC= "now SIGNAL continue_commit";
+[connection server_1]
+[connection server_2_1]
+SET @@GLOBAL.DEBUG= '+d,group_replication_before_commit_hook_wait';
+INSERT INTO t1 values(100);;
+SET DEBUG_SYNC= "now WAIT_FOR signal.group_replication_before_commit_hook_wait_reached";
+SET @@GLOBAL.DEBUG= '-d,group_replication_before_commit_hook_wait';
-1
+0
-SET DEBUG_SYNC= "now SIGNAL signal.primary_action_continue";
+SET DEBUG_SYNC= "now SIGNAL continue_commit";
+[connection server_2_1]
```

### File: `mysql-test/suite/group_replication/t/gr_switch_primary_timeout_begin_transactions_rollback.test`

**Changed lines:**
```diff
+--let $rpl_connection_name= server_1
+--source include/rpl_connection.inc
+
+# Block the transaction, it will block change of primary.
+SET @@GLOBAL.DEBUG= '+d,group_replication_before_commit_hook_wait';
+--send INSERT INTO t1 values(0);
+
+--let $rpl_connection_name= server1
-SET @@GLOBAL.DEBUG= '+d,group_replication_block_primary_action_validation';
+SET DEBUG_SYNC= "now WAIT_FOR signal.group_replication_before_commit_hook_wait_reached";
+SET @@GLOBAL.DEBUG= '-d,group_replication_before_commit_hook_wait';
+
+--let $rpl_connection_name= server2
+--source include/rpl_connection.inc
+--let $rpl_connection_name= server1
-SET DEBUG_SYNC= "now SIGNAL signal.primary_action_continue";
+
+SET DEBUG_SYNC= "now SIGNAL continue_commit";
+
+--let $rpl_connection_name= server_1
+--source include/rpl_connection.inc
+--reap
+--let $rpl_connection_name= server_2_1
+--source include/rpl_connection.inc
+
+# Block the transaction, it will block change of primary.
+SET @@GLOBAL.DEBUG= '+d,group_replication_before_commit_hook_wait';
+--send INSERT INTO t1 values(100);
+
+SET DEBUG_SYNC= "now WAIT_FOR signal.group_replication_before_commit_hook_wait_reached";
+SET @@GLOBAL.DEBUG= '-d,group_replication_before_commit_hook_wait';
+
-SET DEBUG_SYNC= "now SIGNAL signal.primary_action_continue";
+SET DEBUG_SYNC= "now SIGNAL continue_commit";
+
+--let $rpl_connection_name= server_2_1
+--source include/rpl_connection.inc
+--reap
```

### File: `plugin/group_replication/src/group_actions/group_actions_transaction_controller.cc`

**Changed lines:**
```diff
+  mysql_mutex_unlock(&m_run_lock);
-  while (!m_abort && !thd->is_killed()) {
+  while (!thd->is_killed()) {
+    mysql_mutex_lock(&m_run_lock);
+    if (m_abort) {
+      mysql_mutex_unlock(&m_run_lock);
+      break;
+    }
+    mysql_mutex_unlock(&m_run_lock);
+  mysql_mutex_lock(&m_run_lock);
```
