# Patch Context: MYSQL-GH-6d8f902b1481

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6d8f902b1481773b4234ec8bca9b0bd527f7ec9d

### Commit Message
```
[PATCH] Bug#13793813 Removing 3 debug lines from signal handler
 because there can be race conditions during shutdown (DBUG data structures
 have been destroyed)

---
 sql/mysqld.cc | 3 ---
 1 file changed, 3 deletions(-)
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-  DBUG_ENTER("signal_hand");
-      DBUG_PRINT("quit",("signal_handler: calling my_thread_end()"));
-      DBUG_LEAVE;                               // Must match DBUG_ENTER()
```
