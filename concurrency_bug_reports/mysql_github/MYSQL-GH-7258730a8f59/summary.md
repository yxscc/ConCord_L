# MYSQL-GH-7258730a8f59 - MySQL GitHub Commit

## Title
Bug#30192373 MYSQLD CRASH IN BINLOG SETUP DUE TO LCTN IN MAC

- **SHA**: `7258730a8f59460bbb77bf6e624967bf7778c7ff`
- **Author**: Arnab Ray
- **Date**: 2019-11-11T18:56:19.000+05:30
- **Bug ID**: 30192373
- **Search Query**: synchronization fix

## Commit Message
```
Bug#30192373 MYSQLD CRASH IN BINLOG SETUP DUE TO LCTN IN MAC

Post push fix to handle a corner case where a table in a
database with an upper case name is created in NDB Dictionary
and picked up for automatic synchronization

Change-Id: Iefc70fda03c04a52aa5e54b422610941d28b2dc7
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7258730a8f59460bbb77bf6e624967bf7778c7ff
- MySQL Bug: https://bugs.mysql.com/bug.php?id=30192373