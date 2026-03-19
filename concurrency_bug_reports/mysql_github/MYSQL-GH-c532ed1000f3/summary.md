# MYSQL-GH-c532ed1000f3 - MySQL GitHub Commit

## Title
Bug#36275182: Thread pool deadlock seen when setting server offline mode

- **SHA**: `c532ed1000f3e1bb262b8c3d166d715d299d48bb`
- **Author**: Mauritz Sundell
- **Date**: 2024-03-14T17:22:40.000+01:00
- **Bug ID**: 36275182
- **Search Query**: deadlock

## Commit Message
```
Bug#36275182: Thread pool deadlock seen when setting server offline mode

Problem: SET offline_mode=on could hang and make system unresponsive
Root cause: With many connections SET offline_mode could end up writing
so much to the TP notify descriptor that send() would block. If this
happens when the TP waiting_thread is waiting for a mutex held by SET
offline_mode a deadlock would result.

Solution: Add a flag which is set when the notify descriptor is written
to, and cleared by the waiting thread when it drains (reads all
available bytes) the notify descriptor. As long as the flag is set new
kill notifcations do not actually write to the notify descriptor. That
way the capacity of the notify descriptor is not exceeded.
Additional writes before the notify descriptor has been drained are
redundant since the waiting_thread iterates over
all connections in the thread group to identify those that are killed.

Increase the number of connections allowed by mysqltest, to be able to
create the required number of connections.

Change-Id: I8c84c0b9c9e5a4e2312fd6758e07eebc18e7c7a4
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c532ed1000f3e1bb262b8c3d166d715d299d48bb
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36275182