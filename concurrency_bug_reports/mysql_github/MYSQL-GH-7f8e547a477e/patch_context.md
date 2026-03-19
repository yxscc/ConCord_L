# Patch Context: MYSQL-GH-7f8e547a477e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7f8e547a477e5cf0981cb51fc79db805c2fe0f43

### Commit Message
```
[PATCH] Bug#33472935: dict_stats_analyze_index() may always discard
 optimal index-based access paths

Post-push fix: Refactoring to have same assert logic for
dict_index_t and dict_index_constructed_stats_t.
Moving dict_stats_empty_index_stats into
dict_stats_create_index_stats and making
dict_table_t::stats_bg_flag atomic.

Change-Id: I3e103cd577c7d815d0213dd1081820d7b8f2dcf7
---
 storage/innobase/dict/dict0dict.cc        |  19 +-
 storage/innobase/dict/dict0mem.cc         |  35 ---
 storage/innobase/dict/dict0stats.cc       | 329 ++++++++++++----------
 storage/innobase/dict/dict0stats_bg.cc    |   4 +-
 storage/innobase/handler/ha_innodb.cc     |   8 +-
 storage/innobase/handler/ha_innopart.cc   |   2 +-
 storage/innobase/include/dict0mem.h       |  86 +++---
 storage/innobase/include/dict0stats.ic    |  18 +-
 storage/innobase/include/dict0stats_bg.ic |   4 +-
 storage/innobase/include/ut0stage.h       |   2 +-
 10 files changed, 242 insertions(+), 265 deletions(-)
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
-  new_index->stat_n_diff_key_vals = static_cast<uint64_t *>(mem_heap_zalloc(
+  new_index->stats.n_diff_key_vals = static_cast<uint64_t *>(mem_heap_zalloc(
-                           sizeof(*new_index->stat_n_diff_key_vals)));
+                           sizeof(*new_index->stats.n_diff_key_vals)));
-  new_index->stat_n_sample_sizes = static_cast<uint64_t *>(mem_heap_zalloc(
+  new_index->stats.n_sample_sizes = static_cast<uint64_t *>(mem_heap_zalloc(
-                           sizeof(*new_index->stat_n_sample_sizes)));
+                           sizeof(*new_index->stats.n_sample_sizes)));
-  new_index->stat_n_non_null_key_vals = static_cast<uint64_t *>(mem_heap_zalloc(
-      new_index->heap, dict_index_get_n_unique(new_index) *
-                           sizeof(*new_index->stat_n_non_null_key_vals)));
+  new_index->stats.n_non_null_key_vals =
+      static_cast<uint64_t *>(mem_heap_zalloc(
+          new_index->heap, dict_index_get_n_unique(new_index) *
+                               sizeof(*new_index->stats.n_non_null_key_vals)));
-  new_index->stat_index_size = 1;
-  new_index->stat_n_leaf_pages = 1;
+  new_index->stats.index_size = 1;
+  new_index->stats.n_leaf_pages = 1;
```

### File: `storage/innobase/dict/dict0mem.cc`

**Changed lines:**
```diff
-#ifndef UNIV_HOTBACKUP
-
-void dict_index_t::assert_stats_initialized() const {
-  UNIV_MEM_ASSERT_RW_ABORT(stat_n_diff_key_vals,
-                           n_uniq * sizeof(stat_n_diff_key_vals[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(stat_n_sample_sizes,
-                           n_uniq * sizeof(stat_n_sample_sizes[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(stat_n_non_null_key_vals,
-                           n_uniq * sizeof(stat_n_non_null_key_vals[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(&stat_index_size, sizeof(stat_index_size));
-
-  UNIV_MEM_ASSERT_RW_ABORT(&stat_n_leaf_pages, sizeof(stat_n_leaf_pages));
-}
-
-#endif /* !UNIV_HOTBACKUP */
-
-
-#ifndef UNIV_HOTBACKUP
-void dict_index_stats_t::assert_initialized() const {
-  UNIV_MEM_ASSERT_RW_ABORT(n_diff_key_vals,
-                           n_uniq * sizeof(n_diff_key_vals[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(n_sample_sizes, n_uniq * sizeof(n_sample_sizes[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(n_non_null_key_vals,
-                           n_uniq * sizeof(n_non_null_key_vals[0]));
-
-  UNIV_MEM_ASSERT_RW_ABORT(&index_size, sizeof(index_size));
-
-  UNIV_MEM_ASSERT_RW_ABORT(&n_leaf_pages, sizeof(n_leaf_pages));
-}
-#endif /* !UNIV_HOTBACKUP */
```

### File: `storage/innobase/dict/dict0stats.cc`

**Changed lines:**
```diff
- dict_index_t::stat_n_diff_key_vals[] (only allocated, left uninitialized)
- dict_index_t::stat_n_sample_sizes[] (only allocated, left uninitialized)
- dict_index_t::stat_n_non_null_key_vals[] (only allocated, left uninitialized)
+ dict_index_t::stats::n_diff_key_vals[] (only allocated, left uninitialized)
+ dict_index_t::stats::n_sample_sizes[] (only allocated, left uninitialized)
+ dict_index_t::stats::n_non_null_key_vals[] (only allocated, left uninitialized)
-    heap_size += n_uniq * sizeof(index->stat_n_diff_key_vals[0]);
-    heap_size += n_uniq * sizeof(index->stat_n_sample_sizes[0]);
-    heap_size += n_uniq * sizeof(index->stat_n_non_null_key_vals[0]);
+    heap_size += n_uniq * sizeof(index->stats.n_diff_key_vals[0]);
+    heap_size += n_uniq * sizeof(index->stats.n_sample_sizes[0]);
+    heap_size += n_uniq * sizeof(index->stats.n_non_null_key_vals[0]);
-    idx->stat_n_diff_key_vals = (uint64_t *)mem_heap_alloc(
-        heap, idx->n_uniq * sizeof(idx->stat_n_diff_key_vals[0]));
+    idx->stats.n_diff_key_vals = (uint64_t *)mem_heap_alloc(
+        heap, idx->n_uniq * sizeof(idx->stats.n_diff_key_vals[0]));
-    idx->stat_n_sample_sizes = (uint64_t *)mem_heap_alloc(
-        heap, idx->n_uniq * sizeof(idx->stat_n_sample_sizes[0]));
+    idx->stats.n_sample_sizes = (uint64_t *)mem_heap_alloc(
+        heap, idx->n_uniq * sizeof(idx->stats.n_sample_sizes[0]));
-    idx->stat_n_non_null_key_vals = (uint64_t *)mem_heap_alloc(
-        heap, idx->n_uniq * sizeof(idx->stat_n_non_null_key_vals[0]));
+    idx->stats.n_non_null_key_vals = (uint64_t *)mem_heap_alloc(
+        heap, idx->n_uniq * sizeof(idx->stats.n_non_null_key_vals[0]));
-    index->stat_n_diff_key_vals[i] = 0;
-    index->stat_n_sample_sizes[i] = 1;
-    index->stat_n_non_null_key_vals[i] = 0;
+    index->stats.n_diff_key_vals[i] = 0;
+    index->stats.n_sample_sizes[i] = 1;
+    index->stats.n_non_null_key_vals[i] = 0;
-  index->stat_index_size = 1;
-  index->stat_n_leaf_pages = 1;
+  index->stats.index_size = 1;
+  index->stats.n_leaf_pages = 1;
-/** Check whether table's stats are initialized (assert if they are not). */
-static void dict_stats_assert_initialized(
-    const dict_table_t *table) /*!< in: table */
-{
-  ut_a(table->stat_initialized);
+/** Check whether statistics are initialized (assert if they are not). Only
+ in valgrind mode.
+ @param[in] stats_container   structure holding dict_index_stats_t in stats
+ field which are expected to be initialized. Like dict_index_t or
+ dict_index_constructed_stats_t. */
+template <typename T>
+static void dict_stats_assert_initialized(const T &stats_container
+                                          [[maybe_unused]]) {
+  UNIV_MEM_ASSERT_RW_ABORT(
+      stats_container.stats.n_diff_key_vals,
+      stats_container.n_uniq *
... (truncated)
```

### File: `storage/innobase/dict/dict0stats_bg.cc`

**Changed lines:**
```diff
-  table->stats_bg_flag = BG_STAT_IN_PROGRESS;
+  table->stats_bg_flag.store(BG_STAT_IN_PROGRESS);
-  table->stats_bg_flag = BG_STAT_NONE;
+  table->stats_bg_flag.store(BG_STAT_NONE);
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-  ulint stat_n_leaf_pages = index->stat_n_leaf_pages;
+  ulint stat_n_leaf_pages = index->stats.n_leaf_pages;
-  n_diff = index->stat_n_diff_key_vals[i];
+  n_diff = index->stats.n_diff_key_vals[i];
-    n_non_null = index->stat_n_non_null_key_vals[i];
+    n_non_null = index->stats.n_non_null_key_vals[i];
-  const ulint n_leaf = index->stat_n_leaf_pages;
+  const ulint n_leaf = index->stats.n_leaf_pages;
```

### File: `storage/innobase/handler/ha_innopart.cc`

**Changed lines:**
```diff
-    stat_n_leaf_pages = index->stat_n_leaf_pages;
+    stat_n_leaf_pages = index->stats.n_leaf_pages;
```

### File: `storage/innobase/include/dict0mem.h`

**Changed lines:**
```diff
+/** Data structure storing index statistics for query optimization. */
+struct dict_index_stats_t {
+#ifndef UNIV_HOTBACKUP
+  /** approximate number of different key values for this index, for each
+  n-column prefix where 1 <= n <= dict_get_n_unique(index) (the array is
+  indexed from 0 to n_uniq-1); we periodically calculate new estimates */
+  uint64_t *n_diff_key_vals;
+
+  /** number of pages that were sampled  to calculate each of
+  n_diff_key_vals[], e.g. stat_n_sample_sizes[3] pages were sampled to get
+  the number n_diff_key_vals[3]. */
+  uint64_t *n_sample_sizes;
+
+  /* approximate number of non-null key values for this index, for each column
+  where 1 <= n <= dict_get_n_unique(index) (the array is indexed from 0 to
+  n_uniq-1); This is used when innodb_stats_method is "nulls_ignored". */
+  uint64_t *n_non_null_key_vals;
+
+  /** approximate index size in database pages */
+  ulint index_size;
+#endif /* !UNIV_HOTBACKUP */
+  /** approximate number of leaf pages in the index tree */
+  ulint n_leaf_pages;
+};
+
+#endif /* !UNIV_HOTBACKUP */
-  /** approximate number of different key values for this index, for each
-  n-column prefix where 1 <= n <= dict_get_n_unique(index) (the array is
-  indexed from 0 to n_uniq-1); we periodically calculate new estimates */
-  uint64_t *stat_n_diff_key_vals;
-
-  /** number of pages that were sampled  to calculate each of
-  stat_n_diff_key_vals[], e.g. stat_n_sample_sizes[3] pages were sampled to get
-  the number stat_n_diff_key_vals[3]. */
-  uint64_t *stat_n_sample_sizes;
-
-  /* approximate number of non-null key values for this index, for each column
-  where 1 <= n <= dict_get_n_unique(index) (the array is indexed from 0 to
-  n_uniq-1); This is used when innodb_stats_method is "nulls_ignored". */
-  uint64_t *stat_n_non_null_key_vals;
-
-  /** approximate index size in database pages */
-  ulint stat_index_size;
-#endif /* !UNIV_HOTBACKUP */
-  /** approximate number of leaf pages in the index tree */
-  ulint stat_n_leaf_pages;
+  dict_index_stats_t stats;
-
-#ifndef UNIV_HOTBACKUP
-  /** Check whether index's stats are initialized (assert if they are not).*/
... (truncated)
```

### File: `storage/innobase/include/dict0stats.ic`

**Changed lines:**
```diff
-    UNIV_MEM_INVALID(index->stat_n_diff_key_vals,
-                     n_uniq * sizeof(index->stat_n_diff_key_vals[0]));
-    UNIV_MEM_INVALID(index->stat_n_sample_sizes,
-                     n_uniq * sizeof(index->stat_n_sample_sizes[0]));
-    UNIV_MEM_INVALID(index->stat_n_non_null_key_vals,
-                     n_uniq * sizeof(index->stat_n_non_null_key_vals[0]));
-    UNIV_MEM_INVALID(&index->stat_index_size, sizeof(index->stat_index_size));
-    UNIV_MEM_INVALID(&index->stat_n_leaf_pages,
-                     sizeof(index->stat_n_leaf_pages));
+    UNIV_MEM_INVALID(index->stats.n_diff_key_vals,
+                     n_uniq * sizeof(index->stats.n_diff_key_vals[0]));
+    UNIV_MEM_INVALID(index->stats.n_sample_sizes,
+                     n_uniq * sizeof(index->stats.n_sample_sizes[0]));
+    UNIV_MEM_INVALID(index->stats.n_non_null_key_vals,
+                     n_uniq * sizeof(index->stats.n_non_null_key_vals[0]));
+    UNIV_MEM_INVALID(&index->stats.index_size, sizeof(index->stats.index_size));
+    UNIV_MEM_INVALID(&index->stats.n_leaf_pages,
+                     sizeof(index->stats.n_leaf_pages));
```

### File: `storage/innobase/include/dict0stats_bg.ic`

**Changed lines:**
```diff
-  if (!(table->stats_bg_flag & BG_STAT_IN_PROGRESS)) {
+  if (!(table->stats_bg_flag.load() & BG_STAT_IN_PROGRESS)) {
-  table->stats_bg_flag |= BG_STAT_SHOULD_QUIT;
+  table->stats_bg_flag.fetch_or(BG_STAT_SHOULD_QUIT);
```

### File: `storage/innobase/include/ut0stage.h`

**Changed lines:**
```diff
-      m_cur_phase != READ_PK ? m_n_pk_pages : m_pk->stat_n_leaf_pages;
+      m_cur_phase != READ_PK ? m_n_pk_pages : m_pk->stats.n_leaf_pages;
```
