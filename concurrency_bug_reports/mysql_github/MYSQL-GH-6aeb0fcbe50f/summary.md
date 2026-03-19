# MYSQL-GH-6aeb0fcbe50f - MySQL GitHub Commit

## Title
Bug#14100495 VALGRIND: INVALID READ OF SIZE 4 IN CLOSECON_HANDLERTON AND THD_HA_DATA

- **SHA**: `6aeb0fcbe50f289892188ad2b9a09f3fbe70ab8a`
- **Author**: Tor Didriksen
- **Date**: 2012-06-20T09:39:11.000+02:00
- **Bug ID**: 14100495
- **Search Query**: data race

## Commit Message
```
Bug#14100495 VALGRIND: INVALID READ OF SIZE 4 IN CLOSECON_HANDLERTON AND THD_HA_DATA

Disconnect THD from global resources (handlers etc.) before
signalling that the thread is done.
This is done to avoid possible race conditions during shutdown of the server.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6aeb0fcbe50f289892188ad2b9a09f3fbe70ab8a
- MySQL Bug: https://bugs.mysql.com/bug.php?id=14100495