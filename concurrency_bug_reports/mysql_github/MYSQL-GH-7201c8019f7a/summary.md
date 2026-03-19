# MYSQL-GH-7201c8019f7a - MySQL GitHub Commit

## Title
branches/5.1: Fix bug #49001, "SHOW INNODB STATUS deadlock info

- **SHA**: `7201c8019f7a1b485f52fa0dfb13094632c788da`
- **Author**: jyang
- **Date**: 2010-02-03T01:57:32.000Z
- **Bug ID**: N/A
- **Search Query**: deadlock

## Commit Message
```
branches/5.1: Fix bug #49001, "SHOW INNODB STATUS deadlock info
incorrect when deadlock detection aborts". Print the correct
lock owner when recursive function lock_deadlock_recursive()
exceeds its maximum depth LOCK_MAX_DEPTH_IN_DEADLOCK_CHECK.

rb://217, approved by Marko.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7201c8019f7a1b485f52fa0dfb13094632c788da