# Patch Context: MYSQL-GH-d125ff9329a1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d125ff9329a1c4a832e0974b6af224005dd07f09

### Commit Message
```
[PATCH] Bug#36245953 post push fix

X Plugin may have influance on performance-schema data, when its starting.
This may break tests that expect deterministinc results. The test should
either synchronize with X, or X should be disabled.

Fix
===
Disabling X in main.dd_pfs.test

Change-Id: I5283307e4cdcdc4d68ae43b23db440b80c966ecf
---
 mysql-test/t/dd_pfs-master.opt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `mysql-test/t/dd_pfs-master.opt`

**Changed lines:**
```diff
+--innodb-stats-auto-recalc=OFF --loose-mysqlx=0
```
