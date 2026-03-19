# MYSQL-GH-88e355165191 - MySQL GitHub Commit

## Title
BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.

- **SHA**: `88e355165191ae1e4e2b89285529fe3ace32f3d5`
- **Author**: Thayumanavar S
- **Date**: 2018-11-19T05:34:33.000+01:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
BUG#28761869 - LOCK_ORDER: DEADLOCK INVOLVING LOCK_OFFLINE_MODE.

Concurrent execution of the following statements:
SET GLOBAL offline_mode=ON;
SHOW VARIABLES LIKE 'offline_mode';
may result in a server deadlock.
This happens because there is one thread of execution that acquires the locks
LOCK_thd_data, LOCK_global_system_variables , LOCK_offline_mode whereas
the other thread acquires LOCK_global_system_variables, LOCK_offline_mode
and LOCK_thd_data. This incompatible different order of acquisition of locks
results in a deadlock.

The patch fixes this by removing the lock LOCK_offline_mode thereby making
the global variable offline_mode atomic. LOCK_global_system_variables
should not be held when non-super connections are terminated.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/88e355165191ae1e4e2b89285529fe3ace32f3d5