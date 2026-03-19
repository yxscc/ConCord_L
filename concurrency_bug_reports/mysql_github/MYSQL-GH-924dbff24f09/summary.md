# MYSQL-GH-924dbff24f09 - MySQL GitHub Commit

## Title
Bug #31696241: MAIN.MYSQLPUMP FAILS WITH SEGMENTATION FAULT

- **SHA**: `924dbff24f095b9acbaff2d7e576868a359eef7b`
- **Author**: Georgi Kodinov
- **Date**: 2020-10-21T12:33:29.000+02:00
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #31696241: MAIN.MYSQLPUMP FAILS WITH SEGMENTATION FAULT
RB#25303

A stabilization fix to make sure the concurrently accessed structures
are operated within a lock.
Also added a new code to the accepted error codes.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/924dbff24f095b9acbaff2d7e576868a359eef7b