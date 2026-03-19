# MYSQL-GH-0617720df237 - MySQL GitHub Commit

## Title
Bug#29607570 ASSERT M_OPEN_COUNT <= 1 FAILS AT PFS_END_FILE_CLOSE_WAIT_V1 - lock order

- **SHA**: `0617720df23765bcdaa0d6e0a849a088a1c48619`
- **Author**: Christopher Powers
- **Date**: 2019-10-17T19:11:49.000+02:00
- **Bug ID**: 29607570
- **Search Query**: lock order

## Commit Message
```
Bug#29607570 ASSERT M_OPEN_COUNT <= 1 FAILS AT PFS_END_FILE_CLOSE_WAIT_V1 - lock order

Update lock order API to match changes to Performance Schema API.

RB: 22952
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/0617720df23765bcdaa0d6e0a849a088a1c48619
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29607570