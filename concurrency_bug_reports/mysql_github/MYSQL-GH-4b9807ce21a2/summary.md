# MYSQL-GH-4b9807ce21a2 - MySQL GitHub Commit

## Title
Bug#19656296 FIND_ALL_KEYS SPAMS SERVER ERROR LOG WITH DEADLOCK/LOCK WAIT ERRORS

- **SHA**: `4b9807ce21a2d497e12b0310dba6b482b72e3abc`
- **Author**: Tor Didriksen
- **Date**: 2014-10-03T10:48:27.000+02:00
- **Bug ID**: 19656296
- **Search Query**: deadlock

## Commit Message
```
Bug#19656296 FIND_ALL_KEYS SPAMS SERVER ERROR LOG WITH DEADLOCK/LOCK WAIT ERRORS

The server error log gets littered with client-side error messages:
Deadlock found when trying to get lock; try restarting transaction

A deadlock or lock wait timeout is NOT an error,
but a normal occurrence in a transactional database.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/4b9807ce21a2d497e12b0310dba6b482b72e3abc
- MySQL Bug: https://bugs.mysql.com/bug.php?id=19656296