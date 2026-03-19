# Patch Context: MYSQL-GH-f14d2bfcaa22

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f14d2bfcaa224f26b9e7313d13cabd1da2256358

### Commit Message
```
[PATCH] part of WL#6347 InnoDB: Index level compression stats

Protect access to the per index stats container with a mutex. We choose to
use a mutex instead of rwlock because the performance critical part is in
page_zip_compress() and page_zip_decompress() where we need write access.
So a rwlock would not increase the concurrency of the performance critical
code but it is slower to acquire than a mutex.

Hide "map<index_id_t, page_zip_stat_t>" behind a typedef.
---
 storage/innobase/handler/i_s.cc       | 14 +++++++++-----
 storage/innobase/include/page0types.h | 14 ++++++++++----
 storage/innobase/include/page0zip.ic  |  4 ++++
 storage/innobase/page/page0zip.cc     | 18 +++++++++++++++---
 storage/innobase/srv/srv0srv.cc       | 11 +++++++++++
 5 files changed, 49 insertions(+), 12 deletions(-)
```

### File: `storage/innobase/handler/i_s.cc`

**Changed lines:**
```diff
+	/* Create a snapshot of the stats so we do not bump into lock
+	order violations with dict_sys->mutex below. */
+	mutex_enter(&page_zip_stat_per_index_mutex);
+	page_zip_stat_per_index_t		snap (page_zip_stat_per_index);
+	mutex_exit(&page_zip_stat_per_index_mutex);
+
-	map<index_id_t, page_zip_stat_t>::iterator	iter;
-	ulint						i;
+	page_zip_stat_per_index_t::iterator	iter;
+	ulint					i;
-	for (iter = page_zip_stat_per_index.begin(), i = 0;
-	     iter != page_zip_stat_per_index.end();
-	     iter++, i++) {
+	for (iter = snap.begin(), i = 0; iter != snap.end(); iter++, i++) {
```

### File: `storage/innobase/include/page0types.h`

**Changed lines:**
```diff
-/** Compression statistics */
-typedef struct page_zip_stat_struct page_zip_stat_t;
+/** Compression statistics types */
+typedef struct page_zip_stat_struct		page_zip_stat_t;
+typedef map<index_id_t, page_zip_stat_t>	page_zip_stat_per_index_t;
-extern page_zip_stat_t page_zip_stat[PAGE_ZIP_SSIZE_MAX];
-extern map<index_id_t, page_zip_stat_t>	page_zip_stat_per_index;
+extern page_zip_stat_t				page_zip_stat[PAGE_ZIP_SSIZE_MAX];
+/** Statistics on compression, indexed by dict_index_t::id */
+extern page_zip_stat_per_index_t		page_zip_stat_per_index;
+extern ib_mutex_t				page_zip_stat_per_index_mutex;
+#ifdef HAVE_PSI_INTERFACE
+extern mysql_pfs_key_t				page_zip_stat_per_index_mutex_key;
+#endif /* HAVE_PSI_INTERFACE */
```

### File: `storage/innobase/include/page0zip.ic`

**Changed lines:**
```diff
+	mutex_enter(&page_zip_stat_per_index_mutex);
+
+
+	mutex_exit(&page_zip_stat_per_index_mutex);
```

### File: `storage/innobase/page/page0zip.cc`

**Changed lines:**
```diff
-UNIV_INTERN page_zip_stat_t page_zip_stat[PAGE_ZIP_SSIZE_MAX];
+UNIV_INTERN page_zip_stat_t		page_zip_stat[PAGE_ZIP_SSIZE_MAX];
-/* XXX protect this guy with a mutex */
-UNIV_INTERN map<index_id_t, page_zip_stat_t>	page_zip_stat_per_index;
+UNIV_INTERN page_zip_stat_per_index_t	page_zip_stat_per_index;
+/** Mutex protecting page_zip_stat_per_index */
+UNIV_INTERN ib_mutex_t			page_zip_stat_per_index_mutex;
+#ifdef HAVE_PSI_INTERFACE
+UNIV_INTERN mysql_pfs_key_t		page_zip_stat_per_index_mutex_key;
+#endif /* HAVE_PSI_INTERFACE */
+		mutex_enter(&page_zip_stat_per_index_mutex);
+		mutex_exit(&page_zip_stat_per_index_mutex);
+			mutex_enter(&page_zip_stat_per_index_mutex);
+			mutex_exit(&page_zip_stat_per_index_mutex);
+		mutex_enter(&page_zip_stat_per_index_mutex);
+		mutex_exit(&page_zip_stat_per_index_mutex);
+		mutex_enter(&page_zip_stat_per_index_mutex);
+		mutex_exit(&page_zip_stat_per_index_mutex);
```

### File: `storage/innobase/srv/srv0srv.cc`

**Changed lines:**
```diff
+	/* page_zip_stat_per_index_mutex is acquired from:
+	1. page_zip_compress() (after SYNC_FSP)
+	2. page_zip_decompress()
+	3. i_s_cmp_per_index_fill_low() (where SYNC_DICT is acquired)
+	4. innodb_cmp_per_index_update(), no other latches
+	since we do not acquire any other latches while holding this mutex,
+	it can have very low level. We pick SYNC_ANY_LATCH for it. */
+	mutex_create(page_zip_stat_per_index_mutex_key,
+		     &page_zip_stat_per_index_mutex,
+		     SYNC_ANY_LATCH);
+
```
