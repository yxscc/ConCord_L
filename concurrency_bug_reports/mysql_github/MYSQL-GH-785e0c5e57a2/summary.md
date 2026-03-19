# MYSQL-GH-785e0c5e57a2 - MySQL GitHub Commit

## Title
Bug#35599395 Change literal 0 to nullptr where appropriate [noclose]

- **SHA**: `785e0c5e57a2a95b4edb660b988db956fdb43452`
- **Author**: Tor Didriksen
- **Date**: 2024-08-28T16:51:53.000+02:00
- **Bug ID**: 35599395
- **Search Query**: mutex

## Commit Message
```
Bug#35599395 Change literal 0 to nullptr where appropriate [noclose]

Use nullptr rather than zero for arguments to pthread_mutex_init()

Change-Id: Ifb4d51153ac856d6ab316d328a3f0b5a98253224
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/785e0c5e57a2a95b4edb660b988db956fdb43452
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35599395