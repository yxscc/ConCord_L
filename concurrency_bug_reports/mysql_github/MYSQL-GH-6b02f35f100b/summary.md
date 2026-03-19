# MYSQL-GH-6b02f35f100b - MySQL GitHub Commit

## Title
WL#5526: Fix a compilation error on Solaris.

- **SHA**: `6b02f35f100b263639d799806583679e9d655008`
- **Author**: Marko Mäkelä
- **Date**: 2012-03-20T13:28:53.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
WL#5526: Fix a compilation error on Solaris.

MONITOR_ATOMIC_DEC(): Use os_atomic_decrement_uint64() instead of
os_atomic_decrement_ulint().

os_atomic_decrement_uint64(): Define like os_atomic_increment_uint64().
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6b02f35f100b263639d799806583679e9d655008