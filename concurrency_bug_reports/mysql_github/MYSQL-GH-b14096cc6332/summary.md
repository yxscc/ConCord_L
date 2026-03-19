# MYSQL-GH-b14096cc6332 - MySQL GitHub Commit

## Title
Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes, left_side should be atomically set [po

- **SHA**: `b14096cc6332795a3f02e1f4c6f96fdc09c438c3`
- **Author**: Marcin Babij
- **Date**: 2022-08-19T16:24:14.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes, left_side should be atomically set [post-push fix]

Removed CMake changes for using libatomic library.
Fixed the InnoDB to not use mis-aligned atomic.

Change-Id: Ia869106e152111cc2f6972503faf117e9336de7f
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b14096cc6332795a3f02e1f4c6f96fdc09c438c3