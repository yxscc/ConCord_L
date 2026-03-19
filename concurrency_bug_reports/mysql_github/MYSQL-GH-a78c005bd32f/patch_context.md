# Patch Context: MYSQL-GH-a78c005bd32f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a78c005bd32f2dda57d96be38a111c989e5252a8

### Commit Message
```
[PATCH] Bug #23036096 - INNODB LAST DETECTED DEADLOCK NOT SHOWING
 FULL QUERY

POST-PUSH FIX:
- Includes fixing of failed test case

Change-Id: Ia004299bc04419c6e85e1d99046fe8597f60a2d4
---
 mysql-test/suite/innodb/t/deadlock_detect.test | 7 ++++++-
 1 file changed, 6 insertions(+), 1 deletion(-)
```

### File: `mysql-test/suite/innodb/t/deadlock_detect.test`

**Changed lines:**
```diff
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
-
+--source include/count_sessions.inc
+
+--source include/wait_until_count_sessions.inc
+
```
