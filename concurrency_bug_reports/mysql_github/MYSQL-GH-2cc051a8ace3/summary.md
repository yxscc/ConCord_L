# MYSQL-GH-2cc051a8ace3 - MySQL GitHub Commit

## Title
Bug#26762517 - DEADLOCKCHECKER::SEARCH IN LOCK/LOCK0LOCK.CC

- **SHA**: `2cc051a8ace3c28da8a2068cdd2af6df7685c84b`
- **Author**: Satya Bodapati
- **Date**: 2017-09-12T00:03:33.000+05:30
- **Bug ID**: 26762517
- **Search Query**: deadlock

## Commit Message
```
Bug#26762517 - DEADLOCKCHECKER::SEARCH IN LOCK/LOCK0LOCK.CC

Problem:
--------
The DD tables mysql/table_stats, mysql/index_stats are now
updated via attachable RW transactions. It is possible that
they update the same row from different attachable RW
transactions leading to deadlock.

Fix:
----
Although a proper MDL would have prevented deadlock on this table,
since these are stats tables, server wants to handle deadlock
error and abort the update from attachable RW-trx by I_S SELECT.

On debug builds, InnoDB asserts that deadlock on DD tables shouldn't be possible.
In this fix, for these tables, we give exemption to deadlock assert
and return deadlock error to server.

Also exempt these tables from GAP lock assert.

Reviewed-By: Bin Su <bin.x.su@oracle.com>
RB: 17347
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/2cc051a8ace3c28da8a2068cdd2af6df7685c84b
- MySQL Bug: https://bugs.mysql.com/bug.php?id=26762517