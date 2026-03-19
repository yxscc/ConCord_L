# MYSQL-GH-0a7e8c375e73 - MySQL GitHub Commit

## Title
Bug#33542456: Mutex_lock is not movable

- **SHA**: `0a7e8c375e7395e672e03120cd5d810e312b3cdf`
- **Author**: Dyre Tjeldvoll
- **Date**: 2021-11-09T13:09:38.000+01:00
- **Bug ID**: 33542456
- **Search Query**: mutex

## Commit Message
```
Bug#33542456: Mutex_lock is not movable

Problem: Mutex_lock is not movable. Makes it difficult to transfer a
Mutex_lock to an outer scope.

Solution: Make Mutex_lock movable (give it move constructor and move
assignment operator).

Change-Id: I0eacd5d1f38895070c1c59df238e602a70af757f
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/0a7e8c375e7395e672e03120cd5d810e312b3cdf
- MySQL Bug: https://bugs.mysql.com/bug.php?id=33542456