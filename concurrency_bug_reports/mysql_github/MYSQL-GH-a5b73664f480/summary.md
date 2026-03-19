# MYSQL-GH-a5b73664f480 - MySQL GitHub Commit

## Title
Bug #24672442: REPLACE ATOMIC_CLASS.H WITH C++11 ATOMICS

- **SHA**: `a5b73664f48029bad478c21886e9246fe5e2865b`
- **Author**: Steinar H. Gunderson
- **Date**: 2016-09-15T12:18:15.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Bug #24672442: REPLACE ATOMIC_CLASS.H WITH C++11 ATOMICS

Replace our own Atomic_* classes with C++11's std::atomic, which is portable
and lets us do away with compiler-specific intrinsics.

Longer-term, we should probably replace all of my_atomic.h with std::atomic
use, but that's a bit further ahead.

Change-Id: I420e30426b6b59a0cbc90673762b9c6db7d64add
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a5b73664f48029bad478c21886e9246fe5e2865b