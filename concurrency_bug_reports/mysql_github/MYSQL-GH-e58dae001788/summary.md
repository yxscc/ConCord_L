# MYSQL-GH-e58dae001788 - MySQL GitHub Commit

## Title
WL#7655: Remove MY_ATOMIC_MODE_RWLOCKS

- **SHA**: `e58dae0017887faea62bc465d2eeb62f20ef18b2`
- **Author**: Jon Olav Hauglid
- **Date**: 2014-03-19T09:15:03.000+01:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
WL#7655: Remove MY_ATOMIC_MODE_RWLOCKS

This patch removes the MY_ATOMIC_MODE_RWLOCKS atomics implementation
based on mutexes. This means that native atomics support is now required.

The patch simplifies our atomics API, by removing all my_atomic_rwlock_* macros
as well as my_atomic_rwlock_t.

The patch also removes the MY_ATOMIC_MODE_RWLOCKS and 
WITH_ATOMIC_LOCKS CMake parameters.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e58dae0017887faea62bc465d2eeb62f20ef18b2