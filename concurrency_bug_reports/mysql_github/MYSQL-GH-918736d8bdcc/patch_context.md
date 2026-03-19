# Patch Context: MYSQL-GH-918736d8bdcc

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/918736d8bdcce951e2f02fe0fa6fab7bdf007275

### Commit Message
```
[PATCH] Bug #16207700 : PURGE DOES NOT ALWAYS RUN INTO COMPLETION

Fixes race condition for rare opportunity not to wake the purge thread up.
It was not so serious for users, no lost of data, nothing for performance.
The problem only affect for accurate testing around purge.

rb#2036 approved by Sunny.
---
 storage/innobase/srv/srv0srv.cc   | 18 +++++++++++++++---
 storage/innobase/trx/trx0purge.cc |  2 +-
 2 files changed, 16 insertions(+), 4 deletions(-)
```

### File: `storage/innobase/srv/srv0srv.cc`

**Changed lines:**
```diff
-			trx_purge(1, srv_purge_batch_size, true);
+			n_pages_purged += trx_purge(
+				1, srv_purge_batch_size, true);
+	ib_int64_t	sig_count = srv_suspend_thread(slot);
+
-		ib_int64_t	sig_count = srv_suspend_thread(slot);
+		sig_count = srv_suspend_thread(slot);
+
-	ut_a(!slot->suspended);
+	srv_sys_mutex_enter();
+
+	if (slot->suspended) {
+		slot->suspended = FALSE;
+		++srv_sys->n_threads_active[slot->type];
+		ut_a(srv_sys->n_threads_active[slot->type] == 1);
+	}
+
+	srv_sys_mutex_exit();
```

### File: `storage/innobase/trx/trx0purge.cc`

**Changed lines:**
```diff
-	srv_wake_purge_thread_if_not_active();
+	srv_purge_wakeup();
```
