# MYSQL-GH-5c86204c5d4e - MySQL GitHub Commit

## Title
WL#11447 Refactor Audit Log synchronization to get rid of rwlock

- **SHA**: `5c86204c5d4ec981f4b4cb566e25b0d1b9585916`
- **Author**: Marek Szymczak
- **Date**: 2018-06-16T06:59:04.000+02:00
- **Bug ID**: 24353553
- **Search Query**: synchronization fix

## Commit Message
```
WL#11447 Refactor Audit Log synchronization to get rid of rwlock

Replacement of the read-write lock with the lockless synchronization.

Bug fixes
=========
Bug#24353553 AUDIT PLUGIN UDF'S DEADLOCK SERVER WHEN TABLES ARE LOCKED

Reviewed-by
===========
Marc Alff <marc.alff@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/5c86204c5d4ec981f4b4cb566e25b0d1b9585916
- MySQL Bug: https://bugs.mysql.com/bug.php?id=24353553