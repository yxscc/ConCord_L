# MYSQL-GH-bb4c662e0f14 - MySQL GitHub Commit

## Title
Bug#38052282 Profiling detected locks held for too long, unnecessary work performed

- **SHA**: `bb4c662e0f14654db0a57caa9e9b9e74981e3e33`
- **Author**: Alfredo Kojima
- **Date**: 2025-04-14T20:01:50.000-07:00
- **Bug ID**: 38052282
- **Search Query**: mutex

## Commit Message
```
Bug#38052282 Profiling detected locks held for too long, unnecessary work performed

- Removed duplicate calls of endpoint->get_url(), which seems to be more
expensive than expected.
- Connections returned to the connection cache were being reset while the cache
mutex was held. The mutex is now released during the reset operation, since the
reset is an expensive operation involving round-trips to MySQL.

Change-Id: I0269ef7b55bb325b2002665de07345c862f912d5
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/bb4c662e0f14654db0a57caa9e9b9e74981e3e33
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38052282