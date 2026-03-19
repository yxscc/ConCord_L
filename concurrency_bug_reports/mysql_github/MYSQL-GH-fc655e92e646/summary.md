# MYSQL-GH-fc655e92e646 - MySQL GitHub Commit

## Title
wl#9383 INNODB: ADD AN OPTION TO TURN OFF/ON DEADLOCK CHECKER

- **SHA**: `fc655e92e6460da928f03565209a93705ac21dfa`
- **Author**: Shaohua Wang
- **Date**: 2016-07-06T17:37:03.000+08:00
- **Bug ID**: N/A
- **Search Query**: deadlock

## Commit Message
```
wl#9383 INNODB: ADD AN OPTION TO TURN OFF/ON DEADLOCK CHECKER

Deadlock detection code can be expensive when a lots of threads
wait for the same lock. Sometimes, it is much more efficient to
disable deadlock detection and rely on innodb_lock_wait_timeout
to rollback in case of deadlock.

We add a new global configuration variable innodb_deadlock_detect
to enable or disable deadlock detection, default value is ON.

Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
Reviewed-by: Bin Su         <bin.x.su@oracle.com>
RB: 12873
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/fc655e92e6460da928f03565209a93705ac21dfa