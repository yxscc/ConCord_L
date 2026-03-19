# Patch Context: MYSQL-GH-3e9c45a27002

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3e9c45a27002138cb1d96cc8f4db9bc24e36c4c3

### Commit Message
```
[PATCH] Post-push fix: Bug#36507020 relay_log_space_limit GTID and
 large txns may lead to no channel progress

The previous push was supposed to remove the two tests
rpl.rpl_relayspace and rpl.rpl_relay_log_space_limit_deadlock, since
they are superseded by the new tests. But the removals were missed in
the push. This push removes the two tests.

Change-Id: I6258b0983454e112bf3667a67b6e96de56ecb7d1
---
 .../rpl_relay_log_space_limit_deadlock.result |  43 -------
 mysql-test/suite/rpl/r/rpl_relayspace.result  |  19 ----
 .../t/rpl_relay_log_space_limit_deadlock.test | 105 ------------------
 mysql-test/suite/rpl/t/rpl_relayspace.test    |  54 ---------
 4 files changed, 221 deletions(-)
 delete mode 100644 mysql-test/suite/rpl/r/rpl_relay_log_space_limit_deadlock.result
 delete mode 100644 mysql-test/suite/rpl/r/rpl_relayspace.result
 delete mode 100644 mysql-test/suite/rpl/t/rpl_relay_log_space_limit_deadlock.test
 delete mode 100644 mysql-test/suite/rpl/t/rpl_relayspace.test
```

### File: `mysql-test/suite/rpl/r/rpl_relay_log_space_limit_deadlock.result`

**Changed lines:**
```diff
-include/rpl/init_source_replica.inc
-Warnings:
-Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
-Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
-[connection master]
-#
-# 1. Create a table on the master and sync it to the slave
-[connection master]
-CREATE TABLE t1 (i INT);
-include/rpl/sync_to_replica.inc
-#
-# 2. Set some debug points and vars so:
-#  - The slave thinks the relay-log-space-limit was reached
-#  - The slave waits before forcing a relay log rotation
-#  - The wait time between MTS checkpoints is minimal
-[connection slave]
-SET @@GLOBAL.DEBUG= '+d,rpl_set_relay_log_limits';
-SET @@GLOBAL.DEBUG= '+d,rpl_before_forced_rotate';
-SET @@GLOBAL.replica_checkpoint_period= 1;
-#
-# 3. Execute a transaction on the master
-#  - Wait for the IO to be waiting to free space
-#  - Wait for the SQL thread to be waiting for new events
-#  - Sleep an extra seconds for MTS checkpoint sleep
-[connection master]
-INSERT INTO t1 VALUES (0);
-[connection slave]
-#
-# 4. Unblock the code.
-#    The slave should not be stuck and accept new events
-SET @@GLOBAL.DEBUG= '-d,rpl_set_relay_log_limits';
-SET DEBUG_SYNC= 'now SIGNAL signal.rpl_before_forced_rotate_continue';
-SET @@GLOBAL.DEBUG= '-d,rpl_before_forced_rotate';
-[connection master]
-INSERT INTO t1 VALUES (1);
-include/rpl/sync_to_replica.inc
-include/assert.inc ['There are 2 values in table t1']
-#
-# 5. Cleanup
-SET @@GLOBAL.replica_checkpoint_period= REPLICA_CHECKPOINT_PERIOD;
-[connection master]
-DROP TABLE t1;
-include/rpl/deinit.inc
```

### File: `mysql-test/suite/rpl/r/rpl_relayspace.result`

**Changed lines:**
```diff
-include/rpl/init_source_replica.inc
-Warnings:
-Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
-Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
-[connection master]
-include/rpl/stop_replica.inc
-CALL mtr.add_suppression("Replica I.O thread aborted while waiting for relay log");
-create table t1 (a int);
-drop table t1;
-create table t1 (a int);
-drop table t1;
-RESET REPLICA;
-START REPLICA io_thread;
-include/rpl/wait_for_replica_status.inc [Replica_IO_State]
-include/rpl/stop_receiver.inc
-RESET REPLICA;
-include/rpl/start_replica.inc
-include/assert.inc [Assert that source_pos_wait does not timeout nor it returns NULL]
-include/rpl/deinit.inc
```

### File: `mysql-test/suite/rpl/t/rpl_relay_log_space_limit_deadlock.test`

**Changed lines:**
```diff
-# ==== Purpose ====
-#
-# This script proves there is no deadlock between the applier and receiver
-# threads of a slave when relay-log-space-limit is reached.
-#
-# ==== Implementation ====
-#
-# 1. Create a table on the master and sync it to the slave
-# 2. Set some debug points and vars so:
-#    - The slave thinks the relay-log-space-limit was reached
-#    - The slave waits before forcing a relay log rotation
-#    - The wait time between MTS checkpoints is minimal
-# 3. Execute a transaction on the master
-#    - Wait for the IO to be waiting to free space
-#    - Wait for the SQL thread to be waiting for new events
-#    - Sleep an extra seconds for MTS checkpoint sleep
-# 4. Unblock the code.
-#    The slave should not be stuck and accept new events
-# 5. Cleanup
-#
-# ==== References ====
-#
-# Bug#29842426: MUTEX DEADLOCK BETWEEN LOG_SPACE_LOCK AND LOCK_BINLOG_END_POS
-#
-
-# this issue only happened on MTS
-
-
-
-CREATE TABLE t1 (i INT);
-
-
-
-
-SET @@GLOBAL.DEBUG= '+d,rpl_set_relay_log_limits';
-SET @@GLOBAL.DEBUG= '+d,rpl_before_forced_rotate';
-
-# Reduce this to a minimum
-SET @@GLOBAL.replica_checkpoint_period= 1;
-
-
-
-INSERT INTO t1 VALUES (0);
-
-
-
-
-# The MTS checkpoint sleep on the SQL thread wait for new events
-# should be 0.001 seconds
-
... (truncated)
```

### File: `mysql-test/suite/rpl/t/rpl_relayspace.test`

**Changed lines:**
```diff
-# The slave is started with relay_log_space_limit=10 bytes,
-# to force the deadlock after one event.
-
-source include/rpl/init_source_replica.inc;
-connection slave;
-connection master;
-CALL mtr.add_suppression("Replica I.O thread aborted while waiting for relay log");
-# This will generate a master's binlog > 10 bytes
-create table t1 (a int);
-drop table t1;
-create table t1 (a int);
-drop table t1;
-connection slave;
-RESET REPLICA;
-START REPLICA io_thread;
-# Give the I/O thread time to block.
-let $slave_param= Replica_IO_State;
-let $slave_param_value= Waiting for the replica SQL thread to free relay log space;
-source include/rpl/wait_for_replica_status.inc;
-
-# A bug caused the I/O thread to refuse stopping.
-RESET REPLICA;
-
-# The I/O thread stops filling the relay log when it's >10b. And the
-# SQL thread cannot purge this relay log as purge is done only when
-# the SQL thread switches to another relay log, which does not exist
-# here.  So we should have a deadlock.  If it is not resolved
-# automatically we'll detect it with source_pos_wait that waits for
-# farther than 1Ob; it will timeout after 300 seconds (which is inline
-# with the default used for sync_slave_with_master and will protect us
-# against slow test envs); also the slave will probably not cooperate
-# to shutdown (as 2 threads are locked)
-
-# source_pos_wait returns:
-#
-# * >= 0, the number of events the slave had to wait to advance to the
-#         position
-#
-# * -1,   if there was a timeout
-#
-# * NULL, if an error occurred, or the SQL thread was not started,
-#         slave master info is not initialized, the arguments are incorrect
-
-# End of 4.1 tests
```
