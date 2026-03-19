# MYSQL-GH-b9fd2e639750 - MySQL GitHub Commit

## Title
Bug #27158030	INNODB ONLINE ALTER CRASHES WITH CONCURRENT DML

- **SHA**: `b9fd2e639750e3ce41333011af9f11cb5f32f7c5`
- **Author**: Aditya A
- **Date**: 2018-02-09T16:17:26.000+05:30
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #27158030	INNODB ONLINE ALTER CRASHES WITH CONCURRENT DML

PROBLEM
-------
Missing end of log check before accessing
log to determine the length of virtual column.

Fix
---
Check the the end of log record before
accessing the log.

[#rb 18665 Reveiwed by Jimmy ]
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b9fd2e639750e3ce41333011af9f11cb5f32f7c5