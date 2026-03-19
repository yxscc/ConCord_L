# Patch Context: MYSQL-GH-c757fb4d495c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c757fb4d495c83726c48777c61dde2b1f2b9fea9

### Commit Message
```
[PATCH] BUG#35206392: Adding secondary Node, make existing secondary
 nodes to start lagging

Background
----------

There is a Ticker Manager, which ensures that transactions are
committed on the correct side of a view_change. I.e., transactions
certified before the view_change commit before the view_change, and
transactions certified after the view_change commit after the
view_change. This is achieved as follows:
 * The view_change waits for preceding transactions (according to
   global order) to begin committing, before the view_change begins
   to commit.
 * Transactions following the view_change (according to global order)
   wait for the view_change to begin committing, before those
   transactions commit.

On an inbound replication channel, there is a Commit Order Manager,
which ensures that transactions are committed in the same order they
are received. This is achieved by making each transaction wait for
the preceding transaction (according to receive order) to begin
committing, before it commits.

Problem
-------

Whenever these two Managers require different orders, it results in
a deadlock. For example, suppose the following happens:
 * The inbound channel receives T1 before T2.
 * T2 is certified first. Then a view_change occurs. Then T1 is
   certified.
This leads to a deadlock:
 * When T1 is about to commit, it will invoke the Ticket Manager,
   which waits for the view_change.
 * When the view_change is about to commit, it will invoke the Ticket
   Manager, which waits for T2 to commit.
 * When T2 is about to commit, it will invoke the Commit Order
  Manager, which will wait for T1 to commit.
Therefore, this results in a wait cycle, i.e., deadlock.

Solution
--------

We detect the deadlock, enforce the Ticket Manager order and ignore
the Commit Order Manager order. This has the following user-visible
consequences:
 * It may violate replica_preserve_commit_order near
   View_change_log_events. In other words,
   replica_preserve_commit_order no long
```

### File: `mysql-test/suite/group_replication/r/gr_concurrent_ticket_pop_with_channel_2.result`

**Changed lines:**
```diff
+include/group_replication.inc [rpl_server_count=4]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+
+############################################################
+# 1. Bootstrap group on server1.
+#    Start an inbound channel that replicates from server4.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_slave.inc [FOR CHANNEL 'ch1']
+
+############################################################
+# 2. Create table t1 without consuming a GTID to cause a future
+#    `group_replication_recovery` channel error.
+#    The goal is make the join operation as short as possible,
+#    so that we can maximize the number of joins per test.
+#    Join server2 to the group.
+[connection server2]
+SET SESSION sql_log_bin=0;
+CREATE TABLE t1 (c1 INT NOT NULL AUTO_INCREMENT PRIMARY KEY);
+SET SESSION sql_log_bin=1;
+include/start_group_replication.inc
+
+############################################################
+# 3. Create table t1 without consuming a GTID to cause a future
+#    `group_replication_recovery` channel error.
+#    The goal is make the join operation as short as possible,
+#    so that we can maximize the number of joins per test.
+#    Join server3 to the group.
+[connection server3]
+SET SESSION sql_log_bin=0;
+CREATE TABLE t1 (c1 INT NOT NULL AUTO_INCREMENT PRIMARY KEY);
+SET SESSION sql_log_bin=1;
+include/start_group_replication.inc
+
+############################################################
+# 4. Execute a procedure on server4 that commits transactions
+#    "forever" (until we kill the session).
+[connection server4]
+CREATE TABLE t1 (c1 INT NOT NULL AUTO_INCREMENT PRIMARY KEY);
+CREATE EVENT ev1
+ON SCHEDULE
+EVERY 1 SECOND
+DO
... (truncated)
```

### File: `mysql-test/suite/group_replication/r/gr_member_join_with_inbound_channel.result`

**Changed lines:**
```diff
+include/only_with_option.inc [GLOBAL.replica_parallel_workers > 1]
+include/group_replication.inc [rpl_server_count=4]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+# Bootstrap group with server1 as primary and server2, server3 as secondaries.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+# Create inbound channel from server4 to server1
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_slave.inc [FOR CHANNEL 'ch1']
+# Create tables
+[connection server4]
+CREATE TABLE t1 (c1 INT NOT NULL PRIMARY KEY);
+CREATE TABLE t2 (c1 INT NOT NULL PRIMARY KEY);
+include/sync_slave_sql_with_master.inc
+# Make server2 join the group
+[connection server2]
+include/start_group_replication.inc
+# Take a lock on the primary so that T1 will be blocked
+[connection server_1_1]
+LOCK TABLES t1 WRITE;
+# Commit transaction T1 on table t1, then transaction T2 on t2.
+[connection server4]
+INSERT INTO t1 VALUES (1);
+INSERT INTO t2 VALUES (2);
+# Wait until T2 is waiting for T1 to commit.
+[connection server1]
+include/save_error_log_position.inc
+# Join server3 to the group
+[connection server3]
+include/start_group_replication.inc
+# Wait for T2 to commit on server1
+[connection server1]
+include/assert_error_log.inc [server: 1, pattern: The transaction '[a-z0-9\-]*:[0-9]*' will commit out of order with respect to its source to follow the group global order]
+# Verify that t1 is still not committed
+include/assert.inc [There should be one missing GTID]
+[connection server_1_1]
+include/assert.inc [t1 should still be empty]
+# Check that new transactions block as needed, *not* violating replica-preserve-commit-order
+[connection server_4]
+INSERT INTO t2 VALUES (3);
+[connection server_1]
+include/assert.inc [t2 should still have only one element]
+# Unblock T1 and T3 and let them finish
+[connection server_1_1]
... (truncated)
```

### File: `mysql-test/suite/group_replication/r/gr_member_join_with_inbound_channel_error.result`

**Changed lines:**
```diff
+include/only_with_option.inc [GLOBAL.replica_parallel_workers > 1]
+include/group_replication.inc [rpl_server_count=4]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+# Bootstrap group with server1 as primary and server2, server3 as secondaries.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+# Create inbound channel from server4 to server1
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_slave.inc [FOR CHANNEL 'ch1']
+# Suppress errors
+include/suppress_messages.inc
+# Connection 1 suppresses message <Replica SQL for channel 'ch1': Worker .* failed executing transaction '.*' at source log .* Could not execute Write_rows event on table test.t1>.
+# Connection 1 suppresses message <Replica SQL for channel 'ch1': ... The replica coordinator and worker threads are stopped, possibly leaving data in inconsistent state.>.
+# Connection 1 suppresses message <Plugin group_replication reported: 'The requested GTID '.*' was already used, the transaction will rollback.*'>.
+# Connection 2 suppresses message <Replica SQL for channel 'ch1': Worker .* failed executing transaction '.*' at source log .* Could not execute Write_rows event on table test.t1>.
+# Connection 2 suppresses message <Replica SQL for channel 'ch1': ... The replica coordinator and worker threads are stopped, possibly leaving data in inconsistent state.>.
+# Connection 2 suppresses message <Plugin group_replication reported: 'The requested GTID '.*' was already used, the transaction will rollback.*'>.
+# Connection 3 suppresses message <Replica SQL for channel 'ch1': Worker .* failed executing transaction '.*' at source log .* Could not execute Write_rows event on table test.t1>.
+# Connection 3 suppresses message <Replica SQL for channel 'ch1': ... The replica coordinator and worker threads are stopped, possibly leaving data in inconsistent state.>.
+# Connection 3 suppresses message <Plugin group_replication reported: 'The requested GTID '.*' was already used, the transaction will rollback.*'>.
+# Connection 4 suppresses message <Replica SQL for channel 'ch1': Worker .* failed executing transaction '.*' at source log .* Could not execute Write_rows event on table test.t1>.
+# Connection 4 suppresses message <Replica SQL for channel 'ch1': ... The replica coordinator and worker threads are stopped, possibly leaving data in inconsistent state.>.
+# Connection 4 suppresses message <Plugin group_replication reported: 'The requested GTID '.*' was already used, the transaction will rollback.*'>.
+# Create table
+[connection server4]
+CREATE TABLE t1 (c1 INT NOT NULL PRIMARY KEY);
+include/sync_slave_sql_with_master.inc
+# Make server2 join the group
+[connection server2]
+include/start_group_replication.inc
+# Begin a transasction on the group primary so that T1 will be blocked
+[connection server_1_1]
+BEGIN;
+INSERT INTO t1 VALUES (1);
+# Begin a transasction on the group primary so that T3 will be blocked
+[connection server_1_2]
+BEGIN;
+INSERT INTO t1 VALUES (3);
+# Commit transactions T1, T2, T3 on the upstream source.
+# This should eventually lead to the following state on the group primary:
+# T1: blocked by local session
+# T2: certified, waiting for preceding transaction to commit
+# T3: blocked by local session
+[connection server4]
... (truncated)
```

### File: `mysql-test/suite/group_replication/r/gr_rpco_cert_order.result`

**Changed lines:**
```diff
+include/only_with_option.inc [GLOBAL.replica_parallel_workers > 1]
+include/group_replication.inc [rpl_server_count=4]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+
+############################################################
+# 1. Bootstrap group on server1. Configure servers.
+#    Start an inbound channel that replicates from server4.
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+SET SESSION sql_log_bin= 0;
+call mtr.add_suppression("The transaction '[a-z0-9\-]*:[0-9]*' will commit out of order with respect to its source to follow the group global order.");
+SET SESSION sql_log_bin= 1;
+# Adding debug point 'simulate_bgct_rpco_deadlock' to @@GLOBAL.debug
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_slave.inc [FOR CHANNEL 'ch1']
+[connection server2]
+include/start_group_replication.inc
+[connection server3]
+include/start_group_replication.inc
+
+############################################################
+# 2. Schedule transactions in inbound replication channel
+[connection server4]
+CREATE TABLE t1 (c1 INT PRIMARY KEY, c2 LONGTEXT);
+DROP TABLE t1;
+
+############################################################
+# 3. There must be 0 applier threads on server1 with the state
+#    'Waiting for Binlog Group Commit ticket'.
+[connection server1]
+include/assert_grep.inc [There were transactions that did commit out of order with respect to its source to follow the group global order]
+
+############################################################
+# 4. Clean up.
+[connection server4]
+include/sync_slave_sql_with_master.inc
+include/rpl_sync.inc
+[connection server3]
+include/stop_group_replication.inc
+[connection server2]
+include/stop_group_replication.inc
+[connection server1]
+# Removing debug point 'simulate_bgct_rpco_deadlock' from @@GLOBAL.debug
+include/stop_slave.inc [FOR CHANNEL 'ch1']
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_concurrent_ticket_pop_with_channel_2.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+
+[mysqld.2]
+
+[mysqld.3]
+
+[mysqld.4]
+binlog_transaction_dependency_tracking= WRITESET
+
+[ENV]
+SERVER_MYPORT_3=		@mysqld.3.port
+SERVER_MYSOCK_3=		@mysqld.3.socket
+
+SERVER_MYPORT_4=		@mysqld.4.port
+SERVER_MYSOCK_4=		@mysqld.4.socket
```

### File: `mysql-test/suite/group_replication/t/gr_concurrent_ticket_pop_with_channel_2.test`

**Changed lines:**
```diff
+################################################################################
+# Validate that a group with an inbound channel does not block when a member joins.
+#
+# Test:
+# 0. The test requires 4 servers:
+#    server1: group primary with an inbound channel replicating from server3
+#    server2: secondary
+#    server3: secondary
+#    server4: standalone server
+# 1. Bootstrap group on server1.
+#    Start an inbound channel that replicates from server4.
+# 2. Create table t1 without consuming a GTID to cause a future
+#    `group_replication_recovery` channel error.
+#    The goal is make the join operation as short as possible,
+#    so that we can maximize the number of joins per test.
+#    Join server2 to the group.
+# 3. Create table t1 without consuming a GTID to cause a future
+#    `group_replication_recovery` channel error.
+#    The goal is make the join operation as short as possible,
+#    so that we can maximize the number of joins per test.
+#    Join server3 to the group.
+# 4. Begin executing a stored procedure that commits transactions continuously
+#    "forever" (until we kill it).
+# 5. Wait for the duplicate table error on server2 and server3.
+# 6. Attempt to rejoin server2 and server3 50 times.
+# 7. There must be 0 applier threads on server1 with the state
+#    'Waiting for Binlog Group Commit ticket'.
+# 8. Clean up.
+################################################################################
+--let $group_replication_group_name= aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa
+--source include/big_test.inc
+--source include/not_valgrind.inc
+--source include/have_group_replication_plugin.inc
+--let $rpl_group_replication_single_primary_mode =1
+--let $rpl_skip_group_replication_start= 1
+--let $rpl_server_count= 4
+--source include/group_replication.inc
+
+
+--echo
+--echo ############################################################
+--echo # 1. Bootstrap group on server1.
+--echo #    Start an inbound channel that replicates from server4.
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+
+--replace_result $SERVER_MYPORT_4 SERVER_4_PORT
+--eval CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=$SERVER_MYPORT_4 FOR CHANNEL 'ch1'
+
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_member_join_with_inbound_channel.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+
+[mysqld.2]
+
+[mysqld.3]
+
+[mysqld.4]
+binlog_transaction_dependency_tracking=WRITESET
+
+[ENV]
+SERVER_MYPORT_3=               @mysqld.3.port
+SERVER_MYSOCK_3=               @mysqld.3.socket
+
+SERVER_MYPORT_4=               @mysqld.4.port
+SERVER_MYSOCK_4=               @mysqld.4.socket
```

### File: `mysql-test/suite/group_replication/t/gr_member_join_with_inbound_channel.test`

**Changed lines:**
```diff
+################################################################################
+#
+# ==== Purpose ====
+#
+# On a group with an inbound channel on the primary, receiving transactions
+# T1, T2 in this order, if T2 is delivered/certified before T1, and a
+# View_change occurs between the delivery of T2 and T1, verify that the primary
+# bypasses replica-preserve-commit-order and allows T2 to commit before T1.
+#
+# Footnote:
+# The mechanism to bypass replica-preserve-commit-order is necessary in order to
+# avoid the following deadlock, which would occur otherwise:
+#  1. T2 waits for T1 to commit, because of replica-preserve-commit-order
+#  2. T1 waits for the View_change, because transactions delivered/certified
+#     after a view_change must also commit after the view_change (using the
+#     BGC ticket manager).
+#  3. The view change waits for T2, because transactions delivered/certified
+#     before a view_change must also commit before the view_change (using the
+#     BGC ticket manager)
+#
+# ==== Requirements ====
+#
+# Given transactions T1, T2 are delivered in reverse order with a view_change
+# between them:
+#
+# R1. T2 should commit before T1
+# R2. T2 should emit an error message
+# R3. A transactions following the View_change must respect
+#     replica-preserve-commit-order
+#
+# ==== Test steps ====
+#
+# 0. The test requires 4 servers:
+#    server1: group primary with a inbound channel replicating from server3
+#    server2: secondary
+#    server3: secondary
+#    server4: standalone server
+# 1. server1: Bootstrap group.
+#    Start an inbound channel that replicates from server4.
+# 2. server2: join the group.
+# 3. server1: use LOCK TABLES to ensure that T1 will be blocked
+# 4. server4: commit T1 and T2
+# 5. server1: wait until T2 blocks waiting on commit order
+# 6. server3: join the group
+# 7. server1: wait until T2 has committed (which it does because the joining
+#    server forces it to violate replica-preserve-commit-order).
+#    Verify that no transaction blocks waiting for commit order any more.
+#    Verify that T1 has not committed yet.
+#    Verify that gtid_executed is 1 element smaller on server1 than server4.
+#    Verify that there is a warning in the error log.
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_member_join_with_inbound_channel_error.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+
+[mysqld.2]
+
+[mysqld.3]
+
+[mysqld.4]
+binlog_transaction_dependency_tracking=WRITESET
+
+[ENV]
+SERVER_MYPORT_3=               @mysqld.3.port
+SERVER_MYSOCK_3=               @mysqld.3.socket
+
+SERVER_MYPORT_4=               @mysqld.4.port
+SERVER_MYSOCK_4=               @mysqld.4.socket
```

### File: `mysql-test/suite/group_replication/t/gr_member_join_with_inbound_channel_error.test`

**Changed lines:**
```diff
+################################################################################
+#
+# ==== Purpose ====
+#
+# On a group with an inbound channel on the primary, receiving transactions
+# T1, T2 in this order, if T2 is delivered/certified before T1, and a
+# View_change occurs between the delivery of T2 and T1, verify that the primary
+# bypasses replica-preserve-commit-order and allows T2 to commit before T1.
+# Then, verify that a rollback of T1 is propagated to transactions following T2.
+#
+# Footnote:
+# The mechanism to bypass replica-preserve-commit-order is necessary in order to
+# avoid the following deadlock, which would occur otherwise:
+#  1. T2 waits for T1 to commit, because of replica-preserve-commit-order
+#  2. T1 waits for the View_change, because transactions delivered/certified
+#     after a view_change must also commit after the view_change (using the
+#     BGC ticket manager).
+#  3. The view change waits for T2, because transactions delivered/certified
+#     before a view_change must also commit before the view_change (using the
+#     BGC ticket manager)
+#
+# ==== Requirements ====
+#
+# Given transactions T1, T2, delivered in reverse order with a view_change
+# between them, and T3 following them:
+#
+# R1. T2 should commit without waiting for T1
+# R2. T2 should emit an error message
+# R3. If T1 is rolled back, T3 should rollback too.
+#
+# ==== Test overview ====
+#
+# Topology:
+# - The group server1, server2, server3
+# - Initially only server1 and server2 joined
+# - server1 is the primary
+# - server4 replicates to server1.
+#
+# Execution:
+# - server4 executes transactions T1, T2, T3.
+# - server1 receives T1, T2, T3 and begins to process them in parallel.
+# - server1 executes T2 first and does not make progress on T1 and T3. In real
+#   life this can happen by chance, but in the test we enforce it by taking
+#   row locks that block T1 and T3.
+# - server1 finishes executing T2, broadcasts it to the group, and processes it
+#   up to the point where it waits for the preceding transaction (T1) to commit.
+# - server3 joins the group, creating a view change
+# - the view_change will cause a deadlock:
+#   - In order to preserve commit order, T2 is waiting on T1
+#   - In order to keep transactions on the right side of the view_change, the
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_rpco_cert_order.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+
+[mysqld.2]
+
+[mysqld.3]
+
+[mysqld.4]
+binlog_transaction_dependency_tracking= WRITESET
+
+[ENV]
+SERVER_MYPORT_3=   @mysqld.3.port
+SERVER_MYSOCK_3=   @mysqld.3.socket
+
+SERVER_MYPORT_4=   @mysqld.4.port
+SERVER_MYSOCK_4=   @mysqld.4.socket
```

### File: `mysql-test/suite/group_replication/t/gr_rpco_cert_order.test`

**Changed lines:**
```diff
+# Whenever these two Managers require different orders, it results in
+# a deadlock. For example, suppose the following happens:
+#  * The inbound channel receives T1 before T2.
+#  * T2 is certified first. Then a view_change occurs. Then T1 is
+#    certified.
+# This leads to a deadlock:
+#  * When T1 is about to commit, it will invoke the Ticket Manager,
+#    which waits for the view_change.
+#  * When the view_change is about to commit, it will invoke the Ticket
+#    Manager, which waits for T2 to commit.
+#  * When T2 is about to commit, it will invoke the Commit Order
+#    Manager, which will wait for T1 to commit.
+# Therefore, this results in a wait cycle, i.e., deadlock.
+#
+# This rest to simulate the deadlock, through simulate_bgct_rpco_deadlock
+# debug point, which will push additional bgc tickets on the primary
+# (simulate view changes).
+# Primary is not able to satisfy rpco due to random bgct changes in bgc
+# ticketing queue and reordering of transactions before verdict. It
+# detects this situation and breaks rpco.
+
+--source include/big_test.inc
+--source include/have_debug.inc
+--source include/only_mts_replica_parallel_type_logical_clock.inc
+--let $option_name = replica_parallel_workers
+--let $option_operator = >
+--let $option_value = 1
+--source include/only_with_option.inc
+--let $group_replication_group_name= aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa
+--source include/have_group_replication_plugin.inc
+--let $rpl_group_replication_single_primary_mode =1
+--let $rpl_skip_group_replication_start= 1
+--let $rpl_server_count= 4
+--source include/group_replication.inc
+
+
+--echo
+--echo ############################################################
+--echo # 1. Bootstrap group on server1. Configure servers.
+--echo #    Start an inbound channel that replicates from server4.
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+
+SET SESSION sql_log_bin= 0;
+call mtr.add_suppression("The transaction '[a-z0-9\-]*:[0-9]*' will commit out of order with respect to its source to follow the group global order.");
+SET SESSION sql_log_bin= 1;
+
+--let $debug_point= simulate_bgct_rpco_deadlock
+--source include/add_debug_point.inc
... (truncated)
```

### File: `share/messages_to_error_log.txt`

**Changed lines:**
```diff
+ER_RPL_MTA_ALLOW_COMMIT_OUT_OF_ORDER
+  eng "The transaction '%-.192s' will commit out of order with respect to its source to follow the group global order."
+
```

### File: `sql/changestreams/apply/commit_order_queue.cc`

**Changed lines:**
```diff
+    auto next_ticket_nr =
+        this->m_next_commit_sequence_nr->load(std::memory_order_acquire);
-            ticket_nr, NO_SEQUENCE_NR, std::memory_order_release))
-      return ticket_nr;
+            ticket_nr, NO_SEQUENCE_NR, std::memory_order_release)) {
+      this->m_next_commit_sequence_nr->store(Node::NO_SEQUENCE_NR);
+      return next_ticket_nr;
+    }
-  sequence_type sequence_to_return{Node::NO_SEQUENCE_NR};
+  sequence_type next_seq_nr{Node::NO_SEQUENCE_NR};
-    sequence_to_return =
-        this->m_workers[value_to_return].reset_commit_sequence_nr();
+    next_seq_nr = this->m_workers[value_to_return].reset_commit_sequence_nr();
-  return std::make_tuple(value_to_return, sequence_to_return);
+  return std::make_tuple(value_to_return, next_seq_nr);
+  this->m_workers[index].m_next_commit_sequence_nr->store(
+      get_next_sequence_nr(next));
+
+std::tuple<cs::apply::Commit_order_queue::value_type,
+           cs::apply::Commit_order_queue::sequence_type>
+cs::apply::Commit_order_queue::remove(value_type index) {
+  lock::Shared_spin_lock::Guard remove_sentry{
+      this->m_push_pop_lock,
+      lock::Shared_spin_lock::enum_lock_acquisition::SL_EXCLUSIVE};
+  value_type value_to_return{NO_WORKER};
+  value_type previous_worker{NO_WORKER};
+  sequence_type next_seq_nr{Node::NO_SEQUENCE_NR};
+
+  std::tie(value_to_return, previous_worker) = remove_from_commit_queue(index);
+  this->m_commit_queue.clear_state();
+
+  if (value_to_return != NO_WORKER) {
+    next_seq_nr = this->m_workers[value_to_return].reset_commit_sequence_nr();
+
+    if (previous_worker != NO_WORKER) {
+      /*
+        The previous worker will be responsible to unblock the next worker.
+
+        Example:
+        +----------------------+----+----+----+
+        | worker               |  1 |  2 |  3 |
+        | sequence number      | 11 | 12 | 13 |
+        | next sequence number | 12 | 13 | 14 |
+        +----------------------+----+----+----+
+
+        Worker 2 is removed:
+        +----------------------+----+----+
+        | worker               |  1 |  3 |
+        | sequence number      | 11 | 13 |
+        | next sequence number | 13 | 14 |
... (truncated)
```

### File: `sql/changestreams/apply/commit_order_queue.h`

**Changed lines:**
```diff
+    WAITED_OVERTAKE,    // Waited to commit, allowed to commit out of order
+    /** The sequence number for the commit request of the worker scheduled
+        after this one. */
+    memory::Aligned_atomic<Commit_order_queue::sequence_type>
+        m_next_commit_sequence_nr{NO_SEQUENCE_NR};
+
-              this node's worker is been cleared of
+              of the worker scheduled after this one, or NO_SEQUENCE_NR
+              if there is no next worker.
-            in-line to commit and the associated commit order sequence
-            number.
+            in-line to commit and the sequence number for the commit
+            request of the worker scheduled after this one (or NO_SEQUENCE_NR
+            if there is no next worker).
+  /**
+    Removes from the queue and returns the first identifier of the worker
+    that is equal to `index`.
+
+    @return A tuple holding the identifier of the worker equal to `index`
+            and the sequence number for the commit request of the worker
+            scheduled after this one (or NO_SEQUENCE_NR if there is no
+            next worker).
+   */
+  std::tuple<value_type, sequence_type> remove(value_type index);
+
+  /**
+    Removes from the commit queue the first identifier that is equal to `index`.
+
+    @param to_remove The value to remove from the queue.
+
+    @return A tuple, where:
+            - The first component is the removed value, or NO_WORKER if the
+              value was not found.
+            - The second component is the value preceding the removed one,
+              or NO_WORKER if the value was not found, or was found in the
+              first slot.
+   */
+  std::tuple<value_type, value_type> remove_from_commit_queue(
+      value_type to_remove);
```

### File: `sql/rpl_commit_stage_manager.cc`

**Changed lines:**
```diff
+bool Commit_stage_manager::is_ticket_on_its_turn_and_back_ticket_incremented(
+    THD *thd) const {
+  if (!thd->is_applier_thread()) {
+    assert(false);
+    return false;
+  }
+
+  auto &ticket_manager = binlog::Bgc_ticket_manager::instance();
+  auto &ticket_ctx = thd->rpl_thd_ctx.binlog_group_commit_ctx();
+  binlog::BgcTicket ticket(ticket_ctx.get_session_ticket());
+
+  if (ticket == ticket_manager.get_front_ticket() &&
+      ticket < ticket_manager.get_back_ticket()) {
+    return true;
+  }
+
+  return false;
+}
+
```

### File: `sql/rpl_commit_stage_manager.h`

**Changed lines:**
```diff
+  /**
+    Checks if the THD session parameter BGC ticket is active and
+    the BGC back ticket was incremented.
+
+    @param thd The THD session that holds the ticket to check.
+
+    @return True if the THD session parameter BGC ticket is active and
+            the BGC back ticket was incremented, false otherwise.
+  */
+  bool is_ticket_on_its_turn_and_back_ticket_incremented(THD *thd) const;
+
```

### File: `sql/rpl_context.cc`

**Changed lines:**
```diff
+#ifndef NDEBUG
+void Binlog_group_commit_ctx::push_new_ticket() {
+  binlog::Bgc_ticket_manager::instance().push_new_ticket();
+  // we need to pop front in case there are no sessions waiting
+  binlog::Bgc_ticket_manager::instance().pop_front_ticket();
+}
+#endif
+
```

### File: `sql/rpl_context.h`

**Changed lines:**
```diff
+#ifndef NDEBUG
+  /// @brief Pushes new bgc ticket, for testing purposes
+  void push_new_ticket();
+#endif
+
```

### File: `sql/rpl_replica_commit_order_manager.cc`

**Changed lines:**
```diff
+#include "mysql/components/services/log_builtins.h"  // LogErr
+  bool allow_commit_out_of_order{false};
+    else if (allow_commit_out_of_order)
+      this->m_workers[worker->id].m_stage =
+          cs::apply::Commit_order_queue::enum_worker_stage::WAITED_OVERTAKE;
+    /*
+      Wait up to a year for a MDL grant, but do it for 1 second
+      periods.
+    */
+    const unsigned long wait_time{1};
+    MDL_wait::enum_wait_status wait_status{MDL_wait::WS_EMPTY};
-    set_timespec(&abs_timeout, LONG_TIMEOUT);  // Wait for a year
-    auto wait_status = worker_thd->mdl_context.m_wait.timed_wait(
-        worker_thd, &abs_timeout, true,
-        &stage_worker_waiting_for_its_turn_to_commit);
+
+    for (unsigned long total_waited_time = 0; total_waited_time < LONG_TIMEOUT;
+         total_waited_time += wait_time) {
+      set_timespec(&abs_timeout, wait_time);
+      wait_status = worker_thd->mdl_context.m_wait.timed_wait(
+          worker_thd, &abs_timeout, false,
+          &stage_worker_waiting_for_its_turn_to_commit);
+
+      if (wait_status != MDL_wait::WS_EMPTY) {
+        break;
+      }
+
+      /*
+        We reach this point when abs_timeout elapses without a MDL_wait outcome.
+        If this worker session's BGC ticket is active and the BGC back ticket
+        was incremented, it means that there is a following
+        view_change_log_event. Then, we are in a situation where, unless we take
+        action here, a deadlock can potentially occur (but not necessarily; see
+        below).
+
+        * Description of deadlock situation
+
+        1) This server is the primary of Group Replication;
+        2) This is a inbound channel from a source outside of the group;
+        3) We had a commit order: T1, T2
+        4) Transactions were delivered to the group in order T2, T1.
+           This occurs because T2 "overtakes" T1 at any time from when the
+           transactions are assigned to worker until they are delivered to the
+           group. The most common reason is that T2 executes faster, perhaps
+           because T1 is big. However, note that there is no guarantee that
+           delivery order equals broadcast order, so the scenario is possible
+           even if T1 was broadcast before T2.)
+        5) A member joined between T2 and T1.
+
+        * Example of deadlock situation
... (truncated)
```

### File: `sql/rpl_transaction_ctx.cc`

**Changed lines:**
```diff
+#ifndef NDEBUG
+  static std::size_t gno = 0;
+#endif
+
+      DBUG_EXECUTE_IF(
+          "simulate_bgct_rpco_deadlock", ++gno; if (gno % 3 == 0) {
+            thd_ptr->rpl_thd_ctx.binlog_group_commit_ctx().push_new_ticket();
+          });
```

### File: `unittest/gunit/rpl_commit_order_queue-t.cc`

**Changed lines:**
```diff
-              auto this_seq_nr{0};
-              std::tie(this_worker, this_seq_nr) =
-                  scheduled.pop();                 // Pops the head of the
-                                                   // queue and gets own
-                                                   // commit sequence
-                                                   // number
-              auto next_seq_nr = this_seq_nr + 1;  // Calculates which is
-                                                   // the next sequence
-                                                   // number
+              auto next_seq_nr{0};
+              std::tie(this_worker, next_seq_nr) =
+                  scheduled.pop();  // Pops the head of the
+                                    // queue and gets the
+                                    // the next sequence
+                                    // number
-              EXPECT_NE(this_seq_nr, 0);  // NO_SEQUENCE_NR
-              EXPECT_NE(this_seq_nr, 1);  // SEQUENCE_NR_FROZEN
+              EXPECT_NE(next_seq_nr, 0);  // NO_SEQUENCE_NR
+              EXPECT_NE(next_seq_nr, 1);  // SEQUENCE_NR_FROZEN
+TEST_F(Rpl_commit_order_queue_test, Remove) {
+  constexpr cs::apply::Commit_order_queue::value_type total_workers{4};
+  cs::apply::Commit_order_queue queue{total_workers};
+  auto this_worker{cs::apply::Commit_order_queue::NO_WORKER};
+  auto next_seq_nr{0};
+
+  queue.push(0);
+  queue.push(1);
+  queue.push(2);
+  queue.push(3);
+  /*
+    +----------------------+----+----+----+----+
+    | worker               |  0 |  1 |  2 |  3 |
+    | sequence number      |  2 |  3 |  4 |  5 |
+    | next sequence number |  3 |  4 |  5 |  6 |
+    +----------------------+----+----+----+----+
+  */
+  EXPECT_EQ(queue.to_string(), "0, 1, 2, 3, EOF");
+
+  std::tie(this_worker, next_seq_nr) = queue.remove(0);
+  /*
+    +----------------------+----+----+----+
+    | worker               |  1 |  2 |  3 |
+    | sequence number      |  3 |  4 |  5 |
+    | next sequence number |  4 |  5 |  6 |
+    +----------------------+----+----+----+
+  */
+  EXPECT_EQ(this_worker, 0);
+  EXPECT_EQ(next_seq_nr, 3);
+  EXPECT_EQ(queue.to_string(), "1, 2, 3, EOF");
+
... (truncated)
```
