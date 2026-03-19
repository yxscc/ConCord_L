# MYSQL-GH-34dbb8ee5372 - MySQL GitHub Commit

## Title
Bug#30133150 innodb_data_pending_fsyncs shows unreasonable values

- **SHA**: `34dbb8ee5372af654d0e8e4205291bee90d954e5`
- **Author**: Andrzej Jarzabek
- **Date**: 2023-01-17T16:10:59.000+01:00
- **Bug ID**: 30133150
- **Search Query**: concurrent access

## Commit Message
```
Bug#30133150 innodb_data_pending_fsyncs shows unreasonable values

Counter of pending tablespace flushes (fsyncs) provided for diagnostic
purposes was an unsynchronized global variable. Concurrent access from
multiple threads occasionally caused unsigned underflow. Fixed by
replacing with atomic variable.

Change-Id: Ic210da9b5f3fd8b60e09f1e4c5fdbc08baf44fa6
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/34dbb8ee5372af654d0e8e4205291bee90d954e5
- MySQL Bug: https://bugs.mysql.com/bug.php?id=30133150