# Patch Context: MYSQL-GH-4cc7f0a27754

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/4cc7f0a27754fb3d80bb7e7dc4c5da2a31fa7d7d

### Commit Message
```
[PATCH] Bug#37173907 InnoDB ClusterSet Controlled Switchover Fail

 Description:
 ------------
 In a clusterset setup, when autocommit is OFF on all nodes in the cluster,
 a controlled switchover using MySQL Shell fails with an
 "Unknown Error" (MySQL Error 1105 (HY000): Unknown error).

 Analysis:
 ------------
 On the problematic secondary node, upon receiving the asynchronous connection
 failover(acf) channel status, the `Rpl_acf_configuration_handler` performs
 `flush_master_info` but does not commit it, causing `slave_master_info` to
 remain locked. Later, when `RESET REPLICA` on the same node tries to acquire
 a lock on slave_master_info, it fails due to a timeout, leading to the error.

 Scenario:
 Initial state of the Clusterset:
 main_cluster (Source cluster)
  2 nodes :
   127.0.0.1:5001
   127.0.0.1:5000 (current primary)
 replica_cluster (Replica cluster)
   127.0.0.1:6000 (current primary)

 When ClusterSet Controlled Switchover happens:
 During the promotion of replica_cluster to the primary cluster:
 - When changing the replication source of 127.0.0.1:5000 to 127.0.0.1:6000,
   an acf channel status message is sent to 127.0.0.1:5001.
 - In 127.0.0.1:5001, the `Rpl_acf_configuration_handler` attempts to update
   channels status, mainly to set SOURCE_CONNECTION_AUTO_FAILOVER in
   the channel configuration.
 - This update requires flushing the `slave_master_info`
   (channel_change_source_connection_auto_failover()->flush_master_info()).
   However, since 127.0.0.1:5001 is in autocommit=OFF mode,
   the `flush_master_info()` does not get committed.
 During the promotion of main_cluster to the primary cluster:
 - When performing RESET REPLICA on 127.0.0.1:5001, it attempts to acquire
   a lock on `slave_master_info` but fails due to a lock_wait_timeout, causing
   an "Unknown error."

 Fix:
 ----
 When autocommit=0, force a new transaction in
 `channel_change_source_connection_auto_failover()` to prevent table access
 deadlocks when an info repositories
```

### File: `mysql-test/include/rpl_priv_checks_user_configuration.inc`

**Changed lines:**
```diff
+  # We create and commit a transaction here so this include can be run with autocommit=OFF
+  BEGIN;
+  COMMIT;
+
```

### File: `mysql-test/suite/group_replication/r/gr_acf_receive_channel_status_autocommit_off.result`

**Changed lines:**
```diff
+include/group_replication.inc [rpl_server_count=3]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+
+############################################################
+# 1. Deploy a group in single-primary mode on server1 and
+#    server2
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+include/gr_assert_primary_member.inc
+
+############################################################
+# 2. Set autocommit OFF on server2
+[connection server2]
+include/save_sysvars.inc [
+"GLOBAL.autocommit"
+]
+SET @@GLOBAL.autocommit= 0;
+
+############################################################
+# 3. Configure a channel on server2 that replicates from
+#    server3
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_CONNECTION_AUTO_FAILOVER=0, SOURCE_PORT=SERVER_3_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+
+############################################################
+# 4. Start group replication on server2
+include/start_group_replication.inc
+include/gr_assert_secondary_member.inc
+
+############################################################
+# 5. Configure and start a failover channel on server1 that
+#    replicates from server3
+[connection server1]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_CONNECTION_AUTO_FAILOVER=1, SOURCE_PORT=SERVER_3_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+
+############################################################
+# 6. Reset replica on server2
+[connection server2]
+RESET REPLICA ALL FOR CHANNEL 'ch1';
+
+############################################################
+# 7. Clean up.
... (truncated)
```

### File: `mysql-test/suite/group_replication/r/gr_acf_receiver_add_delete_source_autocommit_off.result`

**Changed lines:**
```diff
+include/group_replication.inc [rpl_server_count=5]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+
+# 1. Deploy a 3 members group in single primary mode.
+
+[connection server1]
+include/start_and_bootstrap_group_replication.inc
+[connection server2]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1, SOURCE_CONNECTION_AUTO_FAILOVER=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_group_replication.inc
+[connection server3]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1, SOURCE_CONNECTION_AUTO_FAILOVER=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_group_replication.inc
+
+# 2. Create a replication channel to replicate from server4 to
+#    server1.
+
+[connection server1]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_PORT=SERVER_4_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1, SOURCE_CONNECTION_AUTO_FAILOVER=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+
+# 3. Add replication connection details of server4 and server5
+#    to replication_asynchronous_connection_failover table
+#    through asynchronous_connection_failover_add_source() UDF.
+
+SELECT asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_4, '', 50);
+asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_4, '', 50)
+The UDF asynchronous_connection_failover_add_source() executed successfully.
+SELECT asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_5, '', 40);
+asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_5, '', 40)
+The UDF asynchronous_connection_failover_add_source() executed successfully.
+
+# 4. Start replica for channel ch1.
+
+include/start_slave.inc [FOR CHANNEL 'ch1']
+
+# 5. Verify replication_asynchronous_connection_failover on
+#    server1 has two rows (of server4 and server5) and member action
+#    configuration version value is 2 in
... (truncated)
```

### File: `mysql-test/suite/group_replication/r/gr_acf_receiver_old_primary_rejoin.result`

**Changed lines:**
```diff
+BEGIN;
+COMMIT;
```

### File: `mysql-test/suite/group_replication/r/gr_acf_receiver_old_primary_rejoin_autocommit_off.result`

**Changed lines:**
```diff
+include/group_replication.inc [rpl_server_count=3]
+Warnings:
+Note	####	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	####	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+[connection server1]
+
+############################################################
+# 1. Deploy a group in single-primary mode on server1 and server2.
+[connection server1]
+SET SESSION sql_log_bin= 0;
+BEGIN;
+call mtr.add_suppression("The 'replica applier' thread of channel 'ch1' will error out as this server is a group secondary.");
+call mtr.add_suppression("The 'replica IO' thread of channel 'ch1' will error out as this server is a group secondary.");
+call mtr.add_suppression("Run function 'applier_start' in plugin 'group_replication' failed");
+call mtr.add_suppression("Run function 'thread_start' in plugin 'group_replication' failed");
+call mtr.add_suppression("Replica SQL for channel 'ch1': Fatal error: Failed to run 'applier_start' hook, Error_code: MY-013117");
+call mtr.add_suppression("Replica I/O for channel 'ch1': Fatal error: Failed to run 'thread_start' hook, Error_code: MY-013117");
+call mtr.add_suppression("Plugin group_replication reported: 'Can't start replica IO THREAD of channel 'ch1' when group replication is running with single-primary mode on a secondary member.");
+COMMIT;
+SET SESSION sql_log_bin= 1;
+include/start_and_bootstrap_group_replication.inc
+include/gr_assert_primary_member.inc
+[connection server2]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_CONNECTION_AUTO_FAILOVER=0, SOURCE_PORT=SERVER_3_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+include/start_group_replication.inc
+include/gr_assert_secondary_member.inc
+
+############################################################
+# 2. Configure and start a failover channel on server1 that
+#    replicates from server3.
+[connection server3]
+[connection server1]
+CHANGE REPLICATION SOURCE TO SOURCE_HOST='127.0.0.1', SOURCE_USER='root', SOURCE_AUTO_POSITION=1, SOURCE_CONNECTION_AUTO_FAILOVER=1, SOURCE_PORT=SERVER_3_PORT, SOURCE_CONNECT_RETRY=1, SOURCE_RETRY_COUNT=1 FOR CHANNEL 'ch1';
+Warnings:
+Note	1759	Sending passwords in plain text without SSL/TLS is extremely insecure.
+Note	1760	Storing MySQL user name or password information in the connection metadata repository is not secure and is therefore not recommended. Please consider using the USER and PASSWORD connection options for START REPLICA; see the 'START REPLICA Syntax' in the MySQL Manual for more information.
+SELECT asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_3, '', 50);;
+asynchronous_connection_failover_add_source('ch1', '127.0.0.1', SERVER_MYPORT_3, '', 50)
+The UDF asynchronous_connection_failover_add_source() executed successfully.
+include/start_slave.inc [FOR CHANNEL 'ch1']
+
+############################################################
+# 3. Validate server1 and server2 configuration.
+[connection server1]
+include/assert.inc ['There is 1 row in performance_schema.replication_asynchronous_connection_failover']
+include/assert.inc ['The version of replication_asynchronous_connection_failover must be 1']
+include/assert.inc ['SOURCE_CONNECTION_AUTO_FAILOVER must be enabled on ch1']
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receive_channel_status_autocommit_off.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.2]
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.3]
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[ENV]
+SERVER_MYPORT_3=		@mysqld.3.port
+SERVER_MYSOCK_3=		@mysqld.3.socket
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receive_channel_status_autocommit_off.test`

**Changed lines:**
```diff
+###############################################################################
+# Validate that, with autocommit set to OFF on a secondary member,
+# the `RESET REPLICA` command can be executed on this secondary group member
+# after initiating a failover channel on server1.
+#
+# Test:
+#   0. This test requires three servers:
+#        server1, server2: group
+#        server3: single server
+#   1. Deploy a group in single-primary mode on server1 and
+#      server2
+#   2. Set autocommit= OFF on server2
+#   3. Configure a channel on server2 that replicates from
+#      server3
+#   4. Start group replication on server2
+#   5. Configure and start a failover channel on server1 that
+#      replicates from server3
+#   6. Reset replica on server2
+#   7. Clean up
+#
+# References:
+#  Bug#37173907 InnoDB ClusterSet Controlled Switchover Fail
+###############################################################################
+--source include/big_test.inc
+--source include/have_group_replication_plugin.inc
+--let $rpl_skip_group_replication_start= 1
+--let $rpl_server_count= 3
+--source include/group_replication.inc
+
+
+--echo
+--echo ############################################################
+--echo # 1. Deploy a group in single-primary mode on server1 and
+--echo #    server2
+--let $rpl_connection_name= server1
+--source include/rpl_connection.inc
+--source include/start_and_bootstrap_group_replication.inc
+--source include/gr_assert_primary_member.inc
+
+--echo
+--echo ############################################################
+--echo # 2. Set autocommit OFF on server2
+--let $rpl_connection_name= server2
+--source include/rpl_connection.inc
+let $sysvars_to_save = [
+  "GLOBAL.autocommit"
+];
+--source include/save_sysvars.inc
+SET @@GLOBAL.autocommit= 0;
+
... (truncated)
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receiver_add_delete_source_autocommit_off.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+autocommit=off
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.2]
+autocommit=off
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.3]
+autocommit=off
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.4]
+autocommit=off
+
+[mysqld.5]
+autocommit=off
+
+[ENV]
+SERVER_MYPORT_3=		@mysqld.3.port
+SERVER_MYSOCK_3=		@mysqld.3.socket
+
+SERVER_MYPORT_4=		@mysqld.4.port
+SERVER_MYSOCK_4=		@mysqld.4.socket
+
+SERVER_MYPORT_5=		@mysqld.5.port
+SERVER_MYSOCK_5=		@mysqld.5.socket
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receiver_add_delete_source_autocommit_off.test`

**Changed lines:**
```diff
+################################################################################
+# Verifies that the same properties are present as in the source file when
+# autocommit is set to off.
+################################################################################
+
+--source gr_acf_receiver_add_delete_source.test
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receiver_old_primary_rejoin.test`

**Changed lines:**
```diff
+BEGIN;
+COMMIT;
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receiver_old_primary_rejoin_autocommit_off.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+
+[mysqld.1]
+autocommit=off
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.2]
+autocommit=off
+loose-group_replication_single_primary_mode= TRUE
+loose-group_replication_enforce_update_everywhere_checks= FALSE
+
+[mysqld.3]
+autocommit=off
+
+[ENV]
+SERVER_MYPORT_3=		@mysqld.3.port
+SERVER_MYSOCK_3=		@mysqld.3.socket
```

### File: `mysql-test/suite/group_replication/t/gr_acf_receiver_old_primary_rejoin_autocommit_off.test`

**Changed lines:**
```diff
+################################################################################
+# Verifies that the same properties are present as in the source file when
+# autocommit is set to off.
+#
+################################################################################
+
+--source gr_acf_receiver_old_primary_rejoin.test
```

### File: `sql/rpl_channel_service_interface.cc`

**Changed lines:**
```diff
+#include "sql/transaction.h"  // trans_begin
+  bool thd_created = false;
+  THD *thd = current_thd;
+  if (!thd) {
+    thd_created = true;
+    thd = create_surrogate_thread();
+    thd->set_skip_readonly_check();
+  }
+
+  /*
+    When autocommit= 0, we force a new transaction to prevent
+    table access deadlocks when a master and slave info repositories
+    transaction is executed after changing SOURCE_CONNECTION_AUTO_FAILOVER.
+  */
+  if (thd->variables.option_bits & OPTION_NOT_AUTOCOMMIT) {
+    assert(!(thd->server_status & SERVER_STATUS_IN_TRANS));
+    if (trans_begin(thd)) {
+      unlock_slave_threads(mi);
+      mi->channel_unlock();
+      if (thd_created) delete_surrogate_thread(thd);
+      return true;
+    }
+  }
+
+  /*
+    When autocommit= 0, we force a new transaction to prevent
+    table access deadlocks when a master and slave info repositories
+    transaction is executed after changing SOURCE_CONNECTION_AUTO_FAILOVER.
+  */
+  if (thd->variables.option_bits & OPTION_NOT_AUTOCOMMIT) {
+    if (trans_commit(thd)) {
+      unlock_slave_threads(mi);
+      mi->channel_unlock();
+      if (thd_created) delete_surrogate_thread(thd);
+      return true;
+    }
+  }
+
+  if (thd_created) delete_surrogate_thread(thd);
+
```
