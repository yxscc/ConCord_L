# Patch Context: MYSQL-GH-5c86204c5d4e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/5c86204c5d4ec981f4b4cb566e25b0d1b9585916

### Commit Message
```
[PATCH] WL#11447 Refactor Audit Log synchronization to get rid of
 rwlock

Replacement of the read-write lock with the lockless synchronization.

Bug fixes
=========
Bug#24353553 AUDIT PLUGIN UDF'S DEADLOCK SERVER WHEN TABLES ARE LOCKED

Reviewed-by
===========
Marc Alff <marc.alff@oracle.com>
---
 mysql-test/collections/mysql-5.7-stage.push | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `mysql-test/collections/mysql-5.7-stage.push`

**Changed lines:**
```diff
+# audit_log
+perl mysql-test-run.pl --debug-server --timer --force --parallel=auto --comment=audit_log --vardir=var-audit_log --suite=audit_log --experimental=collections/default.experimental --force-restart
```
