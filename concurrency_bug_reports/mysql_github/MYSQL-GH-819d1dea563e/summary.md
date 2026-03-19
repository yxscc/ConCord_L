# MYSQL-GH-819d1dea563e - MySQL GitHub Commit

## Title
Bug#36425219 log_writer_write_buffer must double-check log.write_lsn after reacquiring mutex

- **SHA**: `819d1dea563e7569d55baadf7ee57ab725b17c52`
- **Author**: Jakub Łopuszański
- **Date**: 2024-03-20T15:05:56.000+01:00
- **Bug ID**: 36425219
- **Search Query**: mutex

## Commit Message
```
Bug#36425219 log_writer_write_buffer must double-check log.write_lsn after reacquiring mutex

The log_writer_write_buffer calls various functions which could
temporarily release log.writer_mutex, which in case of
--innodb_log_writer_threads=OFF
could lead to other threads writing to redo log in between.
In such case the value of log.write_lsn stored in a local variable would
not longer be valid.

This patch lets log_writer_write_buffer return (so that the caller can
retry) in case log.write_lsn has changed value meanwhile.

Change-Id: Ieae034d059a97927e8aaef32d2c119a1295e25c6
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/819d1dea563e7569d55baadf7ee57ab725b17c52
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36425219