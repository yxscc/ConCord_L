# MYSQL-GH-35a048e2d03d - MySQL GitHub Commit

## Title
Bug#34750992 Sync ndb_apply_status race condition

- **SHA**: `35a048e2d03db57e972f6cb53e28a038f7cc6a47`
- **Author**: Magnus Blåudd
- **Date**: 2022-10-31T10:30:07.000+01:00
- **Bug ID**: 34750992
- **Search Query**: race condition

## Commit Message
```
Bug#34750992 Sync ndb_apply_status race condition

Race condition detected during testing when both ndb_binlog thread and
metadata sync attempted to synchronize the ndb_apply_status table. This
caused debug time intentional shutdown with dumping of vital executable
information.

Exclude ndb_apply_status from metadata synch so it's monitored and
(re)created only by the ndb_binlog thread.

Change-Id: I9a84cab8e8b7d3e1cc1643049daea669a7c2ff4a
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/35a048e2d03db57e972f6cb53e28a038f7cc6a47
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34750992