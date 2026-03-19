# MYSQL-GH-7ad19a5c9700 - MySQL GitHub Commit

## Title
Bug#22291505: SWITCH FROM MYSYS ATOMICS TO C++11 ATOMICS IN

- **SHA**: `7ad19a5c9700fb1edcdd3a223999f6ed978a85c4`
- **Author**: Jon Olav Hauglid
- **Date**: 2015-12-02T12:15:41.000+01:00
- **Bug ID**: 22291505
- **Search Query**: atomicity

## Commit Message
```
Bug#22291505: SWITCH FROM MYSYS ATOMICS TO C++11 ATOMICS IN
              CONNECT/DISCONNECT CODE

This patch replaces the usage of my_atomic_* in connect/disconnect
code with C++11 atomics. This simplifies code (no need to remember
to use my_atomic functions every access, not limited to int32/int64).
This also avoid the potential performance issue from the fact that
the my_atomic version of load is really a store.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7ad19a5c9700fb1edcdd3a223999f6ed978a85c4
- MySQL Bug: https://bugs.mysql.com/bug.php?id=22291505