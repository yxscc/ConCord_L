# MYSQL-GH-f97f575d8b6b - MySQL GitHub Commit

## Title
Bug#29597249 TABLESPACE NOT SET IN DD::TABLE OBJECT DURING SYNCHRONIZATION

- **SHA**: `f97f575d8b6b719b4fcc11a09b6b6ed7947c8a95`
- **Author**: Arnab Ray
- **Date**: 2019-04-05T14:34:11.000+05:30
- **Bug ID**: 29597249
- **Search Query**: synchronization fix

## Commit Message
```
Bug#29597249 TABLESPACE NOT SET IN DD::TABLE OBJECT DURING SYNCHRONIZATION

- Synchronization/discovery of tables with tablespaces i.e. disk data
  tables failed to set the tablespace name for the table in the DD
- Fix is to set the tablespace id for such tables during synchronization

Change-Id: Ida78f867eec6102bf1e42ddd241da6d194ae3c8f
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/f97f575d8b6b719b4fcc11a09b6b6ed7947c8a95
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29597249