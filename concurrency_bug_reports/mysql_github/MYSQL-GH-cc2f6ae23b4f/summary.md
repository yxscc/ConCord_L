# MYSQL-GH-cc2f6ae23b4f - MySQL GitHub Commit

## Title
Bug#38591905: Build errors when using -DWITH_LOCK_ORDER=ON

- **SHA**: `cc2f6ae23b4fc531a310a7bcd61fb78c3598d051`
- **Author**: Miroslav Rajcic
- **Date**: 2025-11-03T13:27:16.000+01:00
- **Bug ID**: 38591905
- **Search Query**: lock order

## Commit Message
```
Bug#38591905: Build errors when using -DWITH_LOCK_ORDER=ON

Compiling trunk is broken when building the source configured
with -DWITH_LOCK_ORDER=ON.
With the given configuration, declarations for several performance
schema methods become unavailable, due to being protected with

To resolve the issue, methods must be invoked via PSI_THREAD_CALL() macro.

Change-Id: Ia5c8cdc80f684e237eb6e7d34769b9e67eae8176
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/cc2f6ae23b4fc531a310a7bcd61fb78c3598d051
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38591905