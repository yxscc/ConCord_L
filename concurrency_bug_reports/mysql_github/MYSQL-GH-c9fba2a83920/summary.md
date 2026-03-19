# MYSQL-GH-c9fba2a83920 - MySQL GitHub Commit

## Title
Bug#36841094 concurrent access to Logging::Registry does not scale

- **SHA**: `c9fba2a83920b1d64926736b3e228b97ef0d6bb0`
- **Author**: Jan Kneschke
- **Date**: 2024-07-15T11:23:31.000+02:00
- **Bug ID**: 36841094
- **Search Query**: concurrent access

## Commit Message
```
Bug#36841094 concurrent access to Logging::Registry does not scale

Concurrent logging is doesn't scale as access through the
Logging::Registry is protected with a std::lock_guard which limits read
and write access to 1.

Change
======

- use a std::shared_mutex instead of a std::mutex to allow concurrent
  read and exclusive write access.

Change-Id: Ieb70ed9c6c1d386dca344ad4c70f53ed2beb6006
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c9fba2a83920b1d64926736b3e228b97ef0d6bb0
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36841094