# MYSQL-GH-dcd636788c01 - MySQL GitHub Commit

## Title
Bug#38044378	Router logger acquires lock too often

- **SHA**: `dcd636788c01f4a6c9d70b9fb9fea1b62f874368`
- **Author**: Alfredo Kojima
- **Date**: 2025-06-06T11:26:13.000-07:00
- **Bug ID**: 38044378
- **Search Query**: mutex

## Commit Message
```
Bug#38044378	Router logger acquires lock too often

On every log call, a mutex was acquired to check if the logger
is initialized, even when logging is disabled.

Code was changed to check if logger is already initialized before
acquiring the lock. An additional check is done after the lock
is acquired to avoid double-initialization from races.

Change-Id: I18838e56e2726d18d1f7cc069000f0c08d7b52f4
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/dcd636788c01f4a6c9d70b9fb9fea1b62f874368
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38044378