# Patch Context: MYSQL-GH-069838e5c984

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/069838e5c984dc5f04dc3695f6adcc6e849f89af

### Commit Message
```
[PATCH] wl#4124 k01_mutex.diff handler: remove list_mutex, use
 stat_mutex

---
 sql/ha_ndb_index_stat.cc | 26 +++++++-------------------
 sql/ha_ndb_index_stat.h  |  8 ++++----
 2 files changed, 11 insertions(+), 23 deletions(-)
```

### File: `sql/ha_ndb_index_stat.cc`

**Changed lines:**
```diff
-  pthread_mutex_init(&list_mutex, MY_MUTEX_INIT_FAST);
-  pthread_mutex_destroy(&list_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
-/* caller must hold list_mutex and stat_mutex */
+/* caller must hold stat_mutex */
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
+  pthread_mutex_lock(&ndb_index_stat_thread.stat_mutex);
-        pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
+        pthread_mutex_unlock(&ndb_index_stat_thread.stat_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
+  pthread_mutex_unlock(&ndb_index_stat_thread.stat_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
+  pthread_mutex_lock(&ndb_index_stat_thread.stat_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.stat_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
-  pthread_mutex_lock(&ndb_index_stat_thread.list_mutex);
+  pthread_mutex_lock(&ndb_index_stat_thread.stat_mutex);
-  pthread_mutex_unlock(&ndb_index_stat_thread.list_mutex);
+  pthread_mutex_unlock(&ndb_index_stat_thread.stat_mutex);
```

### File: `sql/ha_ndb_index_stat.h`

**Changed lines:**
```diff
-  /* protect entry lists where needed */
-  pthread_mutex_t list_mutex;
-
-  /* protect and signal changes in stats entries */
+  /*
+    protect stats entry lists where needed
+    protect and signal changes in stats entries
+  */
```
