# Patch Context: MYSQL-GH-0ca139f827df

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0ca139f827dfeb4a3c40ead1b36c4b52f507ace5

### Commit Message
```
[PATCH] Bug #23036096 - INNODB LAST DETECTED DEADLOCK NOT SHOWING
 FULL QUERY

POST-PUSH FIX:
- Includes fixing of failed test case

Change-Id: I8dd955b6028bf6a032f760e8039155c9cc483f99
---
 mysql-test/suite/innodb/include/show_last_deadlock.inc | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `mysql-test/suite/innodb/include/show_last_deadlock.inc`

**Changed lines:**
```diff
-  /query id [0-9]+ [^ ]+ [^ ]+ statistics/query id %NUMBER% %ADDRESS% %USER% statistics/
+  /query id [0-9]+ ([^ ]+|[^ ]+ [^ ]+) [^ ]+ statistics/query id %NUMBER% %ADDRESS% %USER% statistics/
```
