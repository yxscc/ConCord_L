# MYSQL-GH-d125ff9329a1 - MySQL GitHub Commit

## Title
Bug#36245953 post push fix

- **SHA**: `d125ff9329a1c4a832e0974b6af224005dd07f09`
- **Author**: Lukasz Kotula
- **Date**: 2024-02-07T14:42:56.000+01:00
- **Bug ID**: 36245953
- **Search Query**: synchronization fix

## Commit Message
```
Bug#36245953 post push fix

X Plugin may have influance on performance-schema data, when its starting.
This may break tests that expect deterministinc results. The test should
either synchronize with X, or X should be disabled.

Fix
===
Disabling X in main.dd_pfs.test

Change-Id: I5283307e4cdcdc4d68ae43b23db440b80c966ecf
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/d125ff9329a1c4a832e0974b6af224005dd07f09
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36245953