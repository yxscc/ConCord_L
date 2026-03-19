# Patch Context: MYSQL-GH-9d4d6d2fa0fa

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9d4d6d2fa0fa6ea85ee209c324f36d8a1c65bcfc

### Commit Message
```
[PATCH] Bug#36882641 Unstable RPL tests - part 2 The following tests
 were updated to avoid them to fail on several combinations of server
 configurations.

rpl_non_trans_mix_engine_warning
rpl_stm_non_trans_mix_engine_warning

Solution : Changed the location to rpl_nogtid from rpl folder

rpl_stop_slave_with_non_transactional_update

Solution: Changed the terminate_slave_threads_after_set_abort_slave
to terminate_replica_threads_after_set_abort_replica

rpl_non_atomic_ddl
Solution: Test is not prepared to run with GTID_ONLY=1,
skip it on that configuration.

rpl_transaction_ctx_service.test
Solution : When this test runs in sequence with
rpl_replication_observers_example_plugin_channels.test, the latter is
unable to clear the replica. So added RESET REPLICA ALL at the end.

Change-Id: Ib3230fc796eb567d029988b0c527e3aeaab02c83
---
 mysql-test/suite/rpl/t/rpl_non_atomic_ddl.test                  | 1 +
 .../r/rpl_replication_observers_example_plugin_channels.result  | 1 +
 .../t/rpl_replication_observers_example_plugin_channels.test    | 1 +
 .../r/rpl_non_trans_mix_engine_warning.result                   | 0
 .../r/rpl_stm_non_trans_mix_engine_warning.result               | 0
 .../{rpl => rpl_nogtid}/t/rpl_non_trans_mix_engine_warning.test | 0
 .../t/rpl_stm_non_trans_mix_engine_warning.test                 | 0
 .../t/rpl_stop_slave_with_non_transactional_update.test         | 2 +-
 8 files changed, 4 insertions(+), 1 deletion(-)
 rename mysql-test/suite/{rpl => rpl_nogtid}/r/rpl_non_trans_mix_engine_warning.result (100%)
 rename mysql-test/suite/{rpl => rpl_nogtid}/r/rpl_stm_non_trans_mix_engine_warning.result (100%)
 rename mysql-test/suite/{rpl => rpl_nogtid}/t/rpl_non_trans_mix_engine_warning.test (100%)
 rename mysql-test/suite/{rpl => rpl_nogtid}/t/rpl_stm_non_trans_mix_engine_warning.test (100%)
```

### File: `mysql-test/suite/rpl/t/rpl_non_atomic_ddl.test`

**Changed lines:**
```diff
+--source include/not_rpl_gtid_only.inc
```

### File: `mysql-test/suite/rpl_gtid/r/rpl_replication_observers_example_plugin_channels.result`

**Changed lines:**
```diff
+RESET REPLICA ALL;
```

### File: `mysql-test/suite/rpl_gtid/t/rpl_replication_observers_example_plugin_channels.test`

**Changed lines:**
```diff
+RESET REPLICA ALL;
```

### File: `mysql-test/suite/rpl_nogtid/r/rpl_non_trans_mix_engine_warning.result`

### File: `mysql-test/suite/rpl_nogtid/r/rpl_stm_non_trans_mix_engine_warning.result`

### File: `mysql-test/suite/rpl_nogtid/t/rpl_non_trans_mix_engine_warning.test`

### File: `mysql-test/suite/rpl_nogtid/t/rpl_stm_non_trans_mix_engine_warning.test`

### File: `mysql-test/suite/rpl_nogtid/t/rpl_stop_slave_with_non_transactional_update.test`

**Changed lines:**
```diff
-  --let $sync_point = terminate_slave_threads_after_set_abort_slave
+  --let $sync_point = terminate_replica_threads_after_set_abort_replica
```
