# MYSQL-GH-051277c2ffb6 - MySQL GitHub Commit

## Title
Bug#16736461: ATOMIC OPERATIONS USING LOCKS ARE BROKEN, WON'T COMPILE 

- **SHA**: `051277c2ffb6812cd6de156f869d97c9a3e811ad`
- **Author**: Jon Olav Hauglid
- **Date**: 2013-04-30T20:17:42.000+02:00
- **Bug ID**: 16736461
- **Search Query**: atomicity

## Commit Message
```
Bug#16736461: ATOMIC OPERATIONS USING LOCKS ARE BROKEN, WON'T COMPILE 

Compiling with -DMY_ATOMIC_MODE_RWLOCKS=1 or on a platform where
we don't support lock-less atomics (e.g. ARM), was broken.

With rwlocks atomics, my_atomic_rwlock_t was declared to consist of
pthread_mutex_t, while the atomics macros assumed that it contained
mysql_mutex_t.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/051277c2ffb6812cd6de156f869d97c9a3e811ad
- MySQL Bug: https://bugs.mysql.com/bug.php?id=16736461