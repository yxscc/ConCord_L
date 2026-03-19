# MYSQL-GH-bcf70096e0f2 - MySQL GitHub Commit

## Title
A follow-up for the patch which implemented new

- **SHA**: `bcf70096e0f262732ca6721ad510ae26d8f58824`
- **Author**: Dmitry Lenev
- **Date**: 2010-02-03T22:55:46.000+03:00
- **Bug ID**: N/A
- **Search Query**: deadlock

## Commit Message
```
A follow-up for the patch which implemented new
type-of-operation-aware metadata locks and added a
wait-for graph based deadlock detector to the MDL
subsystem (this patch fixed bug #46272 "MySQL 5.4.4,
new MDL: unnecessary deadlock" and bug #37346
"innodb does not detect deadlock between update and
alter table").

Removed unused and redundant method.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/bcf70096e0f262732ca6721ad510ae26d8f58824