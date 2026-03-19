# MYSQL-GH-9d4d6d2fa0fa - MySQL GitHub Commit

## Title
Bug#36882641 Unstable RPL tests - part 2

- **SHA**: `9d4d6d2fa0fa6ea85ee209c324f36d8a1c65bcfc`
- **Author**: Arpit Goswami
- **Date**: 2024-08-20T20:44:38.000+02:00
- **Bug ID**: 36882641
- **Search Query**: atomicity

## Commit Message
```
Bug#36882641 Unstable RPL tests - part 2
The following tests were updated to avoid them to fail on several
combinations of server configurations.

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
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/9d4d6d2fa0fa6ea85ee209c324f36d8a1c65bcfc
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36882641