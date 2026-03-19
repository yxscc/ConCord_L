# Patch Context: MYSQL-GH-74dd66c5b8ad

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/74dd66c5b8add6263afccd4d11d6e64e9dda71c6

### Commit Message
```
[PATCH] WL#13967: Remove binlog_format. Step 1 - Post fix. Revert
 changes in rpl_atomic_ddl and rpl_adomit_ddl_no_binlog tests.

Change-Id: I36ea54c4d18d0f29030cc7fa44887a90bd424a4b
---
 mysql-test/suite/rpl/t/rpl_atomic_ddl.test | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `mysql-test/suite/rpl/t/rpl_atomic_ddl.test`

**Changed lines:**
```diff
+--source include/have_binlog_format_mixed.inc
```
