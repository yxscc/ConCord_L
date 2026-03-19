# MYSQL-GH-4cc7f0a27754 - MySQL GitHub Commit

## Title
Bug#37173907 InnoDB ClusterSet Controlled Switchover Fail

- **SHA**: `4cc7f0a27754fb3d80bb7e7dc4c5da2a31fa7d7d`
- **Author**: Justin Jose
- **Date**: 2024-11-15T12:53:55.000+05:30
- **Bug ID**: 37173907
- **Search Query**: deadlock

## Commit Message
```
Bug#37173907 InnoDB ClusterSet Controlled Switchover Fail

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
 deadlocks when an info repositories transaction is executed after changing
 SOURCE_CONNECTION_AUTO_FAILOVER.

Change-Id: I98312feb34efda1d8064421cb1cbffcba0050b6e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/4cc7f0a27754fb3d80bb7e7dc4c5da2a31fa7d7d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37173907