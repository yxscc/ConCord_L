# MYSQL-GH-b0c1fa0a95fb - MySQL GitHub Commit

## Title
Post fix Bug#31742798 - GROUP REPLICATION NOTIFICATION CRASHES X PLUGIN WHEN THERE IS NOT ACCEPTED C

- **SHA**: `b0c1fa0a95fbeae06fa424ff4eb485d82d18588d`
- **Author**: Lukasz Kotula
- **Date**: 2020-08-17T15:02:56.000+02:00
- **Bug ID**: 31742798
- **Search Query**: synchronization fix

## Commit Message
```
Post fix Bug#31742798 - GROUP REPLICATION NOTIFICATION CRASHES X PLUGIN WHEN THERE IS NOT ACCEPTED CLIENT

Thread that enables synchronization points could be executed after
executing the test.

RB: 24995
Reviewed by: Grzegorz Szwarc <grzegorz.szwarc@oracle.com>
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b0c1fa0a95fbeae06fa424ff4eb485d82d18588d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=31742798