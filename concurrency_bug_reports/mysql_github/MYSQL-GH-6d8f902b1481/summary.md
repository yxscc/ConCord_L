# MYSQL-GH-6d8f902b1481 - MySQL GitHub Commit

## Title
Bug#13793813 Removing 3 debug lines from signal handler because there can be race conditions during 

- **SHA**: `6d8f902b1481773b4234ec8bca9b0bd527f7ec9d`
- **Author**: Bernt M. Johnsen
- **Date**: 2012-03-08T10:44:48.000+01:00
- **Bug ID**: 13793813
- **Search Query**: data race

## Commit Message
```
Bug#13793813 Removing 3 debug lines from signal handler because there can be race conditions during shutdown (DBUG data structures have been destroyed)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6d8f902b1481773b4234ec8bca9b0bd527f7ec9d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=13793813