# MYSQL-GH-b500859ec778 - MySQL GitHub Commit

## Title
Fix atomics on >= Solaris 10. There is no atomic_add_ulong_nv(), use

- **SHA**: `b500859ec778ba315517723250b69993b606bcf4`
- **Author**: Sunny Bains
- **Date**: 2010-11-11T16:30:08.000+11:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Fix atomics on >= Solaris 10. There is no atomic_add_ulong_nv(), use
atomic_add_long_nv() for both increment and decrement and for ulint and lint.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b500859ec778ba315517723250b69993b606bcf4