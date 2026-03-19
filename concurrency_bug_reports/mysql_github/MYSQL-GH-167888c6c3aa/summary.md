# MYSQL-GH-167888c6c3aa - MySQL GitHub Commit

## Title
Applying InnoDB snapshot, fixes BUG#49001

- **SHA**: `167888c6c3aa8a3caea24a1325b22ff02da902ae`
- **Author**: Sergey Vojtovich
- **Date**: 2010-02-26T13:03:23.000+04:00
- **Bug ID**: N/A
- **Search Query**: deadlock

## Commit Message
```
Applying InnoDB snapshot, fixes BUG#49001

Detailed revision comments:

r6545 | jyang | 2010-02-03 03:57:32 +0200 (Wed, 03 Feb 2010) | 8 lines
branches/5.1: Fix bug #49001, "SHOW INNODB STATUS deadlock info
incorrect when deadlock detection aborts". Print the correct
lock owner when recursive function lock_deadlock_recursive()
exceeds its maximum depth LOCK_MAX_DEPTH_IN_DEADLOCK_CHECK.

rb://217, approved by Marko.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/167888c6c3aa8a3caea24a1325b22ff02da902ae