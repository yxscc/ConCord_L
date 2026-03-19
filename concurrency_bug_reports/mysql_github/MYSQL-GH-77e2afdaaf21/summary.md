# MYSQL-GH-77e2afdaaf21 - MySQL GitHub Commit

## Title
Bug#33542456: Mutex_lock is not movable

- **SHA**: `77e2afdaaf2193ee68f2276126351313076da9c2`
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
- GitHub: https://github.com/mysql/mysql-server/commit/77e2afdaaf2193ee68f2276126351313076da9c2
- MySQL Bug: https://bugs.mysql.com/bug.php?id=33542456