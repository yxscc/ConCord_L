# MYSQL-GH-6a1b48445392 - MySQL GitHub Commit

## Title
Bug#28407294: TSAN: DATA RACE DURING XPLUGIN STARTUP

- **SHA**: `6a1b484453920ca71dc383f0625f62915c78315c`
- **Author**: Jon Olav Hauglid
- **Date**: 2018-07-26T15:19:42.000+02:00
- **Bug ID**: 28407294
- **Search Query**: data race

## Commit Message
```
Bug#28407294: TSAN: DATA RACE DURING XPLUGIN STARTUP

Fix two simple data races reported by Thread Sanitizer during
xplugin startup/shutdown. Two static non-atomic variables are
accessed by several threads. Change these to use std::atomic.

Change-Id: Ia7fdebc1b4ea91f9d724941e57be350be3bac5a8
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6a1b484453920ca71dc383f0625f62915c78315c
- MySQL Bug: https://bugs.mysql.com/bug.php?id=28407294