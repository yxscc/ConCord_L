# MYSQL-GH-87f8195b899c - MySQL GitHub Commit

## Title
Add a feature test HAVE_IB_GCC_ATOMIC_BUILTINS_64

- **SHA**: `87f8195b899c2d1d2658c252d4904d02e5de0c22`
- **Author**: Marko Mäkelä
- **Date**: 2012-03-21T12:45:12.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Add a feature test HAVE_IB_GCC_ATOMIC_BUILTINS_64
for GCC-supported 64-bit built-in atomic memory access.
GCC 4.3 does not support 64-bit atomics on 32-bit x86. 4.4 and later do.
The 64-bit atomics are needed in MONITOR_ATOMIC_INC, MONITOR_ATOMIC_DEC.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/87f8195b899c2d1d2658c252d4904d02e5de0c22