# MYSQL-GH-139cafb5bf54 - MySQL GitHub Commit

## Title
WL#13180 Remove function WAIT_UNTIL_SQL_THREAD_AFTER_GTIDS - postfix

- **SHA**: `139cafb5bf5475107d47b0cc3c870e3a1acc5362`
- **Author**: Karolina Szczepankiewicz
- **Date**: 2023-08-17T13:49:04.000+02:00
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
WL#13180 Remove function WAIT_UNTIL_SQL_THREAD_AFTER_GTIDS - postfix

Fix tests failing on daily-trunk:

- MyISAM tests were fixed to include @@concurrent_insert=0. With
  MyISAM, OK is returned before table locks are released.
  Therefore, different session (executing WAIT_FOR_GTID_SET), may
  not see results from statements executed by the applier thread.
- XA tests were tuned to include wait_until_transaction_prepared
  script; XA RECOVER may not show all prepared transactions even
  if the GTIDs were already externalized.
- 'rpl_read_size' synchronization is done with ignore_gtids_on_sync
  turned on; this is due to the fact that we require relay log
  position to be synchronized in MTA before calculating the number
  of reads

Change-Id: I5b6976c3bfc15b80046945b43a78d76bf8b4a59e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/139cafb5bf5475107d47b0cc3c870e3a1acc5362