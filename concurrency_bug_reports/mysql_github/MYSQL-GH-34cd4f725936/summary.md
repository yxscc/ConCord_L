# MYSQL-GH-34cd4f725936 - MySQL GitHub Commit

## Title
Bug#28510691 TSAN: DATA RACE IN SAFE_MUTEX IMPLEMENTATION

- **SHA**: `34cd4f725936c7943c2e5adca236cc03b54c58ea`
- **Author**: Jon Olav Hauglid
- **Date**: 2018-08-16T12:46:32.000+02:00
- **Bug ID**: 28510691
- **Search Query**: data race

## Commit Message
```
Bug#28510691 TSAN: DATA RACE IN SAFE_MUTEX IMPLEMENTATION

Fix data races in safe_mutex_assert_owner() and
safe_mutex_assert_not_owner() by locking safe_mutex_t::global
mutex before inspecting safe_mutex_t contents.

No consequences for release builds as SAFE_MUTEX is
only used for debug builds.

Change-Id: I98745a4301ce724e3f51ba9343e66b7e72165fab
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/34cd4f725936c7943c2e5adca236cc03b54c58ea
- MySQL Bug: https://bugs.mysql.com/bug.php?id=28510691