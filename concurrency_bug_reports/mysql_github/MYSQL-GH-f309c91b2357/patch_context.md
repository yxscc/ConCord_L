# Patch Context: MYSQL-GH-f309c91b2357

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f309c91b23579c1e8c6a815d46792e2b1bff7fa8

### Commit Message
```
[PATCH] Bug#33472935: dict_stats_analyze_index() may always discard
 optimal index-based access paths

Problem:
--------
Both foreground ANALYZE command and the background statistics
thread invoke dict_stats_analyze_index() to gather index
statistics.

These InnoDB persistent statistics are kept in shared dict
objects and read without latching by the cost-based optimizer
to calculate costs for access paths including table scan and
index-based ones.

There are three problems:

  1) When dict_stats_analyze_index() is in progress, empty
     index statistics may be read concurrently by the server.
     For a big enough table, REF access path could be disabled,
     even if it could be much more efficient than table scan.

  2) When dict_stats_analyze_index() does an error return,
     empty index statistics lasts until the next call on the
     same index. There are two possible consequences. One is
     always making table scan due to implied zero table rows.
     The other is disabled REF access path as above.

  3) There is a risk of thread race conditions because
     optimizer is reading statistics without latches.

In these cases, optimal index-based access paths could be
disabled until statistics are refreshed and table scan is used
even for large tables, which can hurt query performance. It is
caused by the lack of locking during statistics calculation and
clearing them at the beginning of the time-consuming calculation.

Analysis:
---------
1. Why the optimizer chooses a bad plan on empty statistics:

The optimizer uses KEY::rec_per_key to estimate selectivity of
join conditions and equality ranges (in the latter case if
the count exceeds sysvar eq_range_index_dive_limit). When the
statistic value is big enough, REF access path is considered
useless.

The rec_per_key statistic is converted from stat_n_diff_key_vals
by innodb_rec_per_key(), and set to stat_n_rows if it is zero as
in empty statistics. So REF access path is always considered
useless for a big eno
```

### File: `mysql-test/suite/innodb/r/index-stats-during-analyze.result`

**Changed lines:**
```diff
+CREATE TABLE t1 (a int primary key auto_increment, b int, key(b));
+insert t1 values (1,1), (2,2);
+SET SESSION DEBUG='+d,dict_stats_simulate_undefined_size';
+analyze table t1;
+Table	Op	Msg_type	Msg_text
+test.t1	analyze	status	OK
+select n_rows,clustered_index_size from mysql.innodb_table_stats where table_name = 't1';
+n_rows	clustered_index_size
+#	1
+select index_name, stat_name, stat_value, sample_size, stat_description from mysql.innodb_index_stats where table_name = 't1';
+index_name	stat_name	stat_value	sample_size	stat_description
+PRIMARY	n_diff_pfx01	#	1	a
+PRIMARY	n_leaf_pages	#	NULL	Number of leaf pages in the index
+PRIMARY	size	#	NULL	Number of pages in the index
+b	n_diff_pfx01	#	1	b
+b	n_diff_pfx02	#	1	b,a
+b	n_leaf_pages	#	NULL	Number of leaf pages in the index
+b	size	#	NULL	Number of pages in the index
+SET SESSION DEBUG='-d,dict_stats_simulate_undefined_size';
+drop table t1;
+create table t1 (a int, b int, key(b));
+SET SESSION DEBUG='+d,dict_stats_simulate_tree_change';
+analyze table t1;
+Table	Op	Msg_type	Msg_text
+test.t1	analyze	status	OK
+select n_rows,clustered_index_size from mysql.innodb_table_stats where table_name = 't1';
+n_rows	clustered_index_size
+#	97
+select index_name, stat_name, stat_value, sample_size, stat_description from mysql.innodb_index_stats where table_name = 't1';
+index_name	stat_name	stat_value	sample_size	stat_description
+GEN_CLUST_INDEX	n_diff_pfx01	#	20	DB_ROW_ID
+GEN_CLUST_INDEX	n_leaf_pages	#	NULL	Number of leaf pages in the index
+GEN_CLUST_INDEX	size	#	NULL	Number of pages in the index
+b	n_diff_pfx01	#	18	b
+b	n_diff_pfx02	#	18	b,DB_ROW_ID
+b	n_leaf_pages	#	NULL	Number of leaf pages in the index
+b	size	#	NULL	Number of pages in the index
+SET SESSION DEBUG='-d,dict_stats_simulate_tree_change';
+drop table t1;
+create table t1 (a int primary key auto_increment, b int);
+create table t2 (a int primary key auto_increment, b int, c int, key(b));
+analyze table t1;
+Table	Op	Msg_type	Msg_text
+test.t1	analyze	status	OK
+analyze table t2;
+Table	Op	Msg_type	Msg_text
+test.t2	analyze	status	OK
+SET SESSION DEBUG='+d,fetch_number_of_rows_info_const';
+SET eq_range_index_dive_limit = 1;
+EXPLAIN select * from t2 where b = 1;
... (truncated)
```

### File: `mysql-test/suite/innodb/t/index-stats-during-analyze.test`

**Changed lines:**
```diff
+#
+# Bug#33472935 dict_stats_analyze_index() may always discard optimal index-based access paths
+#
+# Tests that make sure that index statistics are not empty for non-empty tables.
+# Calculation of index statistics can be time consuming for large tables and reading
+# them in some contexts (i.e. query optimization) is not locking. Before the fix of Bug#33472935
+# it was possible to get empty statistics for not empty tables. It was caused by the
+# lack of locking during stats calculation and clearing them before time-consuming
+# calculation. Or by error happening during that process. Those tests make sure it
+# works at every point of the statistics calculation process.
+#
+
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+
+
+
+#
+# Verify error return: undefined tree size.
+#
+
+CREATE TABLE t1 (a int primary key auto_increment, b int, key(b));
+insert t1 values (1,1), (2,2);
+
+SET SESSION DEBUG='+d,dict_stats_simulate_undefined_size';
+
+analyze table t1;
+--sorted_result
+--replace_column 1 #
+select n_rows,clustered_index_size from mysql.innodb_table_stats where table_name = 't1';
+--sorted_result
+--replace_column 3 #
+select index_name, stat_name, stat_value, sample_size, stat_description from mysql.innodb_index_stats where table_name = 't1';
+
+SET SESSION DEBUG='-d,dict_stats_simulate_undefined_size';
+drop table t1;
+
+
+
+#
+# Verify error return: tree change.
+#
+
+create table t1 (a int, b int, key(b));
+# Prepare 16384 rows to get a tree with more than one level ...
+--disable_query_log
+insert t1 values (1, 1);
+let $i=14;
+while ($i)
+{
... (truncated)
```

### File: `sql/debug_sync.cc`

**Changed lines:**
```diff
-void conditional_sync_point(std::string name) {
+void conditional_sync_point(std::string name, unsigned short timeout) {
+    if (timeout) {
+      act += " TIMEOUT " + std::to_string(timeout);
+    }
```

### File: `sql/debug_sync.h`

**Changed lines:**
```diff
-extern void conditional_sync_point(std::string name);
+extern void conditional_sync_point(std::string name,
+                                   unsigned short timeout = 0);
+/**
+  Set a sync point that is activated by setting
+  @@debug='d,syncpoint_NAME', and which will emit the signal
+  "reached_NAME" and wait for the signal "continue_NAME"
+
+  @param[in] NAME The name of the debug symbol. This should indicate
+    the logical point in time in the code flow where it
+    appears. Usually it should have the form "before_EVENT" or
+    "after_EVENT", where EVENT identifies something that the code
+    does. EVENT might for instance be the name of a function in the
+    source code.  The sync point might be reused by multiple tests, so
+    the name should relate to what the server does and not the test
+    scenario.
+
+  @param[in] TIMEOUT Timeout to use during conditional wait_for.
+*/
+#define CONDITIONAL_SYNC_POINT_TIMEOUT(NAME, TIMEOUT) \
+  conditional_sync_point(NAME, TIMEOUT)
+
+#define CONDITIONAL_SYNC_POINT_TIMEOUT(NAME, TIMEOUT)
```

### File: `sql/table.cc`

**Changed lines:**
```diff
-    int error = table->file->info(HA_STATUS_VARIABLE | HA_STATUS_NO_LOCK);
+    uint flags = HA_STATUS_VARIABLE | HA_STATUS_NO_LOCK;
+    DBUG_EXECUTE_IF("fetch_number_of_rows_info_const",
+                    { flags |= HA_STATUS_CONST; });
+    int error = table->file->info(flags);
```

### File: `storage/innobase/btr/btr0cur.cc`

**Changed lines:**
```diff
-/** Estimates the number of different key values in a given index, for
- each n-column prefix of the index where 1 <= n <=
- dict_index_get_n_unique(index). The estimates are stored in the array
- index->stat_n_diff_key_vals[] (indexed 0..n_uniq-1) and the number of pages
- that were sampled is saved in index->stat_n_sample_sizes[]. If
- innodb_stats_method is nulls_ignored, we also record the number of non-null
- values for each prefix and stored the estimates in array
- index->stat_n_non_null_key_vals.
- @return true if the index is available and we get the estimated numbers,
- false if the index is unavailable. */
-    dict_index_t *index) /*!< in: index */
-{
+    dict_index_t *index, dict_index_stats_t *index_stats) {
-    index->stat_n_diff_key_vals[j] = BTR_TABLE_STATS_FROM_SAMPLE(
+    index_stats->n_diff_key_vals[j] = BTR_TABLE_STATS_FROM_SAMPLE(
-    add_on = index->stat_n_leaf_pages /
+    add_on = index_stats->n_leaf_pages /
-    index->stat_n_diff_key_vals[j] += add_on;
+    index_stats->n_diff_key_vals[j] += add_on;
-    index->stat_n_sample_sizes[j] = n_sample_pages;
+    index_stats->n_sample_sizes[j] = n_sample_pages;
-    /* Update the stat_n_non_null_key_vals[] with our
-    sampled result. stat_n_non_null_key_vals[] is created
+    /* Update the n_non_null_key_vals[] with our
+    sampled result. n_non_null_key_vals[] is created
-    along with stat_n_diff_key_vals[] array */
+    along with n_diff_key_vals[] array */
-      index->stat_n_non_null_key_vals[j] =
+      index_stats->n_non_null_key_vals[j] =
```

### File: `storage/innobase/dict/dict0dd.cc`

**Changed lines:**
```diff
-      dict_table_stats_latch_create(m_table, true);
+      dict_table_stats_latch_create_lazy(m_table, true);
+      dict_table_stats_compute_mutex_create_lazy(m_table, true);
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
+/** Allocate and init a dict_table_t's stats compute mutex.
+This function must not be called concurrently on the same table object.
+@param[in,out]  table_void      table whose stats compute mutex to create */
+static void dict_table_stats_compute_mutex_alloc(void *table_void) {
+  dict_table_t *table = static_cast<dict_table_t *>(table_void);
+
+  table->stats_compute_mutex =
+      ut::new_withkey<ib_mutex_t>(UT_NEW_THIS_FILE_PSI_KEY);
+
+  ut_a(table->stats_compute_mutex != nullptr);
+
+  mutex_create(LATCH_ID_DICT_TABLE_STATS_COMPUTE, table->stats_compute_mutex);
+}
+
+/** Deinit and free a dict_table_t's stats compute mutex.
+This function must not be called concurrently on the same table object.
+@param[in,out]  table   table whose stats compute mutex to free */
+static void dict_table_stats_compute_mutex_free(dict_table_t *table) {
+  mutex_free(table->stats_compute_mutex);
+  ut::delete_(table->stats_compute_mutex);
+}
+
-void dict_table_stats_latch_create(dict_table_t *table, bool enabled) {
+void dict_table_stats_latch_create_lazy(dict_table_t *table, bool enabled) {
+/** Create a dict_table_t's stats compute mutex or delay for lazy creation.
+This function is only called from either single threaded environment
+or from a thread that has not shared the table object with other threads.
+@param[in,out]  table   table whose stats compute mutex to create
+@param[in]      enabled if false then the latch is disabled
+and dict_table_stats_compute_lock()/unlock() become noop on this table. */
+void dict_table_stats_compute_mutex_create_lazy(dict_table_t *table,
+                                                bool enabled) {
+  if (!enabled) {
+    table->stats_compute_mutex = nullptr;
+    table->stats_compute_mutex_created = os_once::DONE;
+    return;
+  }
+
+  /* We create this lazily the first time it is used. */
+  table->stats_compute_mutex = nullptr;
+  table->stats_compute_mutex_created = os_once::NEVER_DONE;
+}
+
+/** Destroy a dict_table_t's stats compute mutex.
+This function is only called from either single threaded environment
+or from a thread that has not shared the table object with other threads.
+@param[in,out]  table   table whose stats compute mutex to destroy */
+void dict_table_stats_compute_mutex_destroy(dict_table_t *table) {
+  if (table->stats_compute_mutex_created == os_once::DONE &&
+      table->stats_compute_mutex != nullptr) {
... (truncated)
```

### File: `storage/innobase/dict/dict0stats.cc`

**Changed lines:**
```diff
+#include "sql/debug_sync.h"
-  we do not need the stats_latch (thus we pass false below). The
-  dict_table_stats_lock()/unlock() routines will do nothing. */
-  dict_table_stats_latch_create(t, false);
+  we do not need the stats_latch and stats_compute_mutex (thus we pass false
+  below). The dict_table_stats_lock()/unlock()
+  dict_table_stats_compute_lock()/unlock() routines will do nothing. */
+  dict_table_stats_latch_create_lazy(t, false);
+  dict_table_stats_compute_mutex_create_lazy(t, false);
+  dict_table_stats_compute_mutex_destroy(t);
-  dict_index_t *index;
-
-  for (index = table->first_index(); index != nullptr; index = index->next()) {
+  for (auto index : table->indexes) {
+template <typename T>
-    const dict_index_t *index [[maybe_unused]]) /*!< in: index */
+    const T *index [[maybe_unused]]) /*!< in: index */
+/** Empty index statistics structure values.
+@param[in,out]  index_stats   index statistics to empty
+@param[in]      index         index to get number of unique fields */
+static void dict_stats_empty_index_stats(dict_index_stats_t *index_stats,
+                                         dict_index_t *index) {
+  ut_ad(!(index->type & DICT_FTS));
+  ut_ad(!(index->type & DICT_IBUF));
+
+  const size_t n_uniq = index->n_uniq;
+
+  for (size_t i = 0; i < n_uniq; i++) {
+    index_stats->n_diff_key_vals[i] = 0;
+    index_stats->n_sample_sizes[i] = 1;
+    index_stats->n_non_null_key_vals[i] = 0;
+  }
+
+  index_stats->index_size = 1;
+  index_stats->n_leaf_pages = 1;
+}
+
+/**
+Calculates the necessary size of heap to store dict_index_stats_t for the
+given index.
+@param[in] index index for which heap calculation needs to be made
+@return Necessary size of heap which will store dict_index_stats_t of index */
+static size_t dict_stats_index_stats_heap_size(const dict_index_t *index) {
+  return sizeof(dict_index_stats_t) +
+         dict_index_get_n_unique(index) *
+             (sizeof(dict_index_stats_t::n_diff_key_vals[0]) +
+              sizeof(dict_index_stats_t::n_sample_sizes[0]) +
+              sizeof(dict_index_stats_t::n_non_null_key_vals[0]));
+}
+
... (truncated)
```

### File: `storage/innobase/dict/mem.cc`

**Changed lines:**
```diff
+  dict_table_stats_compute_mutex_destroy(table);
+
-  dict_table_stats_latch_create(table, true);
+  dict_table_stats_latch_create_lazy(table, true);
+
+  /* mutex is enabled */
+  dict_table_stats_compute_mutex_create_lazy(table, true);
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-                  "Mutex used for AHI disabling and enabling.")};
+                  "Mutex used for AHI disabling and enabling."),
+    PSI_MUTEX_KEY(dict_table_stats_compute_mutex, 0, 0, PSI_DOCUMENT_ME)};
-@param[in]      flag            what information is requested
-@param[in]      is_analyze      True if called from "::analyze()".
+@param[in]    flag            what information is requested
+                              HA_STATUS_NO_LOCK is supported only for:
+                              ha_statistics::delete_length
+                              it is not supported for others like:
+                              ha_statistics::records
+                              But it will not lock for the duration of stats
+                              calculation. Only during copy to make sure
+                              stats are consistent.
+@param[in]      is_analyze    True if called from "::analyze()".
-  uint64_t n_rows;
+  uint64_t n_rows{0};
-  if (flag & HA_STATUS_VARIABLE) {
-    ulint stat_clustered_index_size;
-    ulint stat_sum_of_other_index_sizes;
-
-    if (!(flag & HA_STATUS_NO_LOCK)) {
-      dict_table_stats_lock(ib_table, RW_S_LATCH);
-    }
+  ulint stat_clustered_index_size{0};
+  ulint stat_sum_of_other_index_sizes{0};
-    ut_a(ib_table->stat_initialized);
-
-    n_rows = ib_table->stat_n_rows;
+  if (flag & (HA_STATUS_VARIABLE | HA_STATUS_CONST)) {
+    dict_table_stats_lock(ib_table, RW_S_LATCH);
-    stat_clustered_index_size = ib_table->stat_clustered_index_size;
+    info_low_table_stats(flag, ib_table, n_rows, stat_clustered_index_size,
+                         stat_sum_of_other_index_sizes);
-    stat_sum_of_other_index_sizes = ib_table->stat_sum_of_other_index_sizes;
+    info_low_key(flag, ib_table);
-    if (!(flag & HA_STATUS_NO_LOCK)) {
-      dict_table_stats_unlock(ib_table, RW_S_LATCH);
-    }
+    dict_table_stats_unlock(ib_table, RW_S_LATCH);
+  }
+  if (flag & HA_STATUS_VARIABLE) {
-  if (!(flag & HA_STATUS_NO_LOCK)) {
-    dict_table_stats_lock(ib_table, RW_S_LATCH);
+  if (srv_force_recovery >= SRV_FORCE_NO_IBUF_MERGE) {
+    goto func_exit;
+
+  } else if (flag & HA_STATUS_ERRKEY) {
+    const dict_index_t *err_index;
+
+    ut_a(m_prebuilt->trx);
... (truncated)
```

### File: `storage/innobase/handler/ha_innodb.h`

**Changed lines:**
```diff
+                                HA_STATUS_NO_LOCK is supported only for:
+                                ha_statistics::delete_length
+                                it is not supported for others like:
+                                ha_statistics::records
+                                But it will not lock for the duration of stats
+                                calculation. Only during copy to make sure
+                                stats are consistent.
+
+  /** Get the table stats.
+  @param[in]  flag       flag indicating which statistics to return
+  @param[in]  ib_table   table
+  @param[out] n_rows     estimated number of rows
+  @param[out] stat_clustered_index_size      size of the clustered index
+  @param[out] stat_sum_of_other_index_sizes  total size of all indexes */
+  void info_low_table_stats(uint flag, const dict_table_t *ib_table,
+                            uint64_t &n_rows, ulint &stat_clustered_index_size,
+                            ulint &stat_sum_of_other_index_sizes) const;
+
+  /** Get number of records per key. Save them into array ib_table->key_info.
+  @param[in]      flag      flag indicating which statistics to return
+  @param[in,out]  ib_table  table */
+  void info_low_key(uint flag, const dict_table_t *ib_table);
```

### File: `storage/innobase/handler/ha_innopart.cc`

**Changed lines:**
```diff
+                                HA_STATUS_NO_LOCK is supported only for:
+                                ha_statistics::delete_length
+                                it is not supported for others like:
+                                ha_statistics::records
+                                But it will not lock for the duration of stats
+                                calculation. Only during copy to make sure
+                                stats are consistent.
-      if ((flag & HA_STATUS_NO_LOCK) == 0) {
-        dict_table_stats_lock(ib_table, RW_S_LATCH);
-      }
-
-      ut_ad(ib_table->stat_initialized);
+      uint64_t stat_n_rows{0};
-      n_rows += ib_table->stat_n_rows;
-      if (ib_table->stat_n_rows > max_rows) {
-        max_rows = ib_table->stat_n_rows;
-        biggest_partition = i;
-      }
+      dict_table_stats_lock(ib_table, RW_S_LATCH);
-      stat_clustered_index_size += ib_table->stat_clustered_index_size;
+      info_low_table_stats(ib_table, stat_clustered_index_size,
+                           stat_sum_of_other_index_sizes, stat_n_rows);
-      stat_sum_of_other_index_sizes += ib_table->stat_sum_of_other_index_sizes;
+      dict_table_stats_unlock(ib_table, RW_S_LATCH);
-      if ((flag & HA_STATUS_NO_LOCK) == 0) {
-        dict_table_stats_unlock(ib_table, RW_S_LATCH);
+      n_rows += stat_n_rows;
+      if (stat_n_rows > max_rows) {
+        max_rows = stat_n_rows;
+        biggest_partition = i;
-    if ((flag & HA_STATUS_NO_LOCK) == 0) {
-      dict_table_stats_lock(ib_table, RW_S_LATCH);
-    }
+    dict_table_stats_lock(ib_table, RW_S_LATCH);
-    ut_ad(ib_table->stat_initialized);
-
-    for (ulong i = 0; i < table->s->keys; i++) {
-      ulong j;
-      /* We could get index quickly through internal
-      index mapping with the index translation table.
-      The identity of index (match up index name with
-      that of table->key_info[i]) is already verified in
-      innopart_get_index(). */
-      dict_index_t *index = innopart_get_index(biggest_partition, i);
-
-      if (index == nullptr) {
-        ib::error(ER_IB_MSG_596)
-            << "Table " << ib_table->name
-            << " contains fewer indexes than expected." << TROUBLESHOOTING_MSG;
-        break;
... (truncated)
```

### File: `storage/innobase/handler/ha_innopart.h`

**Changed lines:**
```diff
+                                HA_STATUS_NO_LOCK is supported only for:
+                                ha_statistics::delete_length
+                                it is not supported for others like:
+                                ha_statistics::records
+                                But it will not lock for the duration of stats
+                                calculation. Only during copy to make sure
+                                stats are consistent.
+  void info_low_table_stats(const dict_table_t *ib_table,
+                            ulint &stat_clustered_index_size,
+                            ulint &stat_sum_of_other_index_sizes,
+                            uint64_t &stat_n_rows) const;
+  void info_low_rec_per_key(const dict_table_t *ib_table, uint64_t max_rows,
+                            uint biggest_partition);
```

### File: `storage/innobase/include/btr0cur.h`

**Changed lines:**
```diff
- index->stat_n_diff_key_vals[] (indexed 0..n_uniq-1) and the number of pages
- that were sampled is saved in index->stat_n_sample_sizes[]. If
+ index_stats->n_diff_key_vals[] (indexed 0..n_uniq-1) and the number of
+ pages that were sampled is saved in index_stats->n_sample_sizes[]. If
- index->stat_n_non_null_key_vals.
+ index_stats->n_non_null_key_vals.
+ @param[in]     index
+                    Index for which statistics will be computed.
+ @param[out]    index_stats
+                    Computed index statistics. Writes are not synchronised.
+                    Object should be exclusively owned by the caller.
-bool btr_estimate_number_of_different_key_vals(
-    dict_index_t *index); /*!< in: index */
+bool btr_estimate_number_of_different_key_vals(dict_index_t *index,
+                                               dict_index_stats_t *index_stats);
```

### File: `storage/innobase/include/dict0dict.h`

**Changed lines:**
```diff
-void dict_table_stats_latch_create(dict_table_t *table, bool enabled);
+void dict_table_stats_latch_create_lazy(dict_table_t *table, bool enabled);
+
+/** Create a dict_table_t's stats compute mutex or delay for lazy creation.
+This function is only called from either single threaded environment
+or from a thread that has not shared the table object with other threads.
+@param[in,out]  table   table whose stats compute mutex to create
+@param[in]      enabled if false then the latch is disabled
+and dict_table_stats_compute_lock()/unlock() become noop on this table. */
+void dict_table_stats_compute_mutex_create_lazy(dict_table_t *table,
+                                                bool enabled);
+/** Destroy a dict_table_t's stats compute mutex.
+This function is only called from either single threaded environment
+or from a thread that has not shared the table object with other threads.
+@param[in,out]  table   table whose stats compute mutex to destroy */
+void dict_table_stats_compute_mutex_destroy(dict_table_t *table);
+
+/** Acquire table's statistics compute lock.
+@param[in]      table           table whose stats to lock */
+void dict_table_stats_compute_lock(dict_table_t *table);
+
+/** Unlock the lock locked by dict_table_stats_compute_lock().
+@param[in]      table           table whose stats to unlock */
+void dict_table_stats_compute_unlock(dict_table_t *table);
+
```

### File: `storage/innobase/include/dict0dict.ic`

**Changed lines:**
```diff
- Notice that this operation is not protected by any latch, the number is
- approximate. */
+Notice that this operation is not protected by any latch, the number is
+approximate. */
- Notice that this operation is not protected by any latch, the number is
- approximate. */
+Notice that this operation is not protected by any latch, the number is
+approximate. */
```

### File: `storage/innobase/include/dict0mem.h`

**Changed lines:**
```diff
+  /** Creation state of 'stats_compute_mutex'. */
+  std::atomic<os_once::state_t> stats_compute_mutex_created;
+
+  /** Mutex protecting table and index statistics calculation process. */
+  ib_mutex_t *stats_compute_mutex;
+
+/* Data structure storing index statistics. Used as temporary state during
+statistics calculation. The final version of statistics for reading by
+optimizer are stored in dict_index_t.*/
+struct dict_index_stats_t {
+  /*----------------------*/
+  /** Statistics for query optimization */
+  /** @{ */
+  uint64_t *n_diff_key_vals;
+  uint64_t *n_sample_sizes;
+  uint64_t *n_non_null_key_vals;
+  ulint index_size;
+  ulint n_leaf_pages;
+  /** @} */
+
+  unsigned type : DICT_IT_BITS;
+
+  unsigned n_uniq : 10;
+};
+
```

### File: `storage/innobase/include/sync0sync.h`

**Changed lines:**
```diff
+extern mysql_pfs_key_t dict_table_stats_compute_mutex_key;
```

### File: `storage/innobase/include/sync0types.h`

**Changed lines:**
```diff
+  SYNC_TABLE_STATS_COMPUTE,
+  LATCH_ID_DICT_TABLE_STATS_COMPUTE,
```

### File: `storage/innobase/sync/sync0debug.cc`

**Changed lines:**
```diff
+  LEVEL_MAP_INSERT(SYNC_TABLE_STATS_COMPUTE);
+    case SYNC_TABLE_STATS_COMPUTE:
+  LATCH_ADD_MUTEX(DICT_TABLE_STATS_COMPUTE, SYNC_TABLE_STATS_COMPUTE,
+                  dict_table_stats_compute_mutex_key);
+
```

### File: `storage/innobase/sync/sync0sync.cc`

**Changed lines:**
```diff
+mysql_pfs_key_t dict_table_stats_compute_mutex_key;
```

### File: `unittest/gunit/xplugin/xpl/stubs/misc.cc`

**Changed lines:**
```diff
-void conditional_sync_point(std::string) {}
+void conditional_sync_point(std::string, unsigned short) {}
```
