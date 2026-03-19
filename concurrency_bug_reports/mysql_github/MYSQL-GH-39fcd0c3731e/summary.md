# MYSQL-GH-39fcd0c3731e - MySQL GitHub Commit

## Title
Bug#38201771: Invalid lock usage in connection_control component

- **SHA**: `39fcd0c3731e995389b9f5db9b768e5a8d834233`
- **Author**: Miroslav Rajcic
- **Date**: 2025-08-06T05:39:28.000+02:00
- **Bug ID**: 38201771
- **Search Query**: mutex

## Commit Message
```
Bug#38201771: Invalid lock usage in connection_control component

Fix non-functional mutex locking code in connection_control
component (within Failed_attempts_list_imp class).

Change-Id: Ie8e833dc2c501ca7fdd9876c831644b6a6884bfd
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/39fcd0c3731e995389b9f5db9b768e5a8d834233
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38201771