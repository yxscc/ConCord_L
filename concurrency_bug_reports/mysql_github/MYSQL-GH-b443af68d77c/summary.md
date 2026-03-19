# MYSQL-GH-b443af68d77c - MySQL GitHub Commit

## Title
Bug #14117145     SPURIOUS TEST FAILURES, TEST PERFORMANCE_SCHEMA.CONNECTION

- **SHA**: `b443af68d77c8c9ff66bcbf197000c382d7cd94e`
- **Author**: Mayank Prasad
- **Date**: 2012-05-25T19:17:42.000+05:30
- **Bug ID**: N/A
- **Search Query**: synchronization fix

## Commit Message
```
Bug #14117145     SPURIOUS TEST FAILURES, TEST PERFORMANCE_SCHEMA.CONNECTION

Details:
 - There were continuous disconnect statements one after another,
   without synchronization. That was causing race conditions.

Fix:
 - Wait for each disconnect to finish explicitly and then do
   further disconnect.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b443af68d77c8c9ff66bcbf197000c382d7cd94e