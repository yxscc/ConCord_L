# Patch Context: MYSQL-GH-595701bfe013

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/595701bfe013a37cc0efbb0e34a05500c562a70c

### Commit Message
```
[PATCH] We need to release the lock and trx sys mutex to preserve the
 latching order.

---
 storage/innobase/lock/lock0lock.c | 14 ++++++++++----
 1 file changed, 10 insertions(+), 4 deletions(-)
```

### File: `storage/innobase/lock/lock0lock.c`

**Changed lines:**
```diff
+	/* This is to preserve latching order. */
+	if (have_lock_trx_sys_mutex) {
+		trx_sys_mutex_exit();
+
+		lock_mutex_exit();
+	}
+
-	if (!have_lock_trx_sys_mutex) {
-		lock_mutex_enter();
+	/* Either way we need to (re)acquire the mutexes. */
+	lock_mutex_enter();
-		trx_sys_mutex_enter();
-	}
+	trx_sys_mutex_enter();
```
