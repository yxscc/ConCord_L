# Patch Context: MYSQL-GH-65a9cf1dd6a0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/65a9cf1dd6a05fb29d120259cff8020cdf24528c

### Commit Message
```
[PATCH] Bug#36186180 Updating histograms on offloaded tables can
 deadlock

When running ANALYZE TABLE UPDATE HISTOGRAM on a table that has been
loaded into the secondary engine the UPDATE HISTOGRAM command updates
both the primary and secondary table share with a snapshot of the
histograms. If, while histograms are being updated, another thread runs
a query that is offloaded to the secondary engine and this triggers the
creation of the secondary table share, then we can end up with a
deadlock where: 1) the histogram update thread is waiting on the
secondary share to be constructed before it can release histogram MDL,
and 2) the offloaded query is waiting for histogram MDL to be relased
before it can finish constructing the secondary share because part of
the work involved in constructing the table share involves retrieving
the histograms on the table from the dictionary.

This problem does not happen for tables that exist only in the primary
engine since we lock and open such tables before acquiring MDL on the
histograms. However, for tables that also exist in the secondary engine
we attempt to retrieve the secondary share at the point where we update
the primary share, so after having acquired MDL on the histograms, and
this creates the possibility of a deadlock.

This patch removes histograms from the secondary engine table share
altogether, thus avoiding the need the need to update both the primary
and secondary share when updating histograms. When optimizing an
offloaded query we are still able to use the histograms on the primary
table share. This saves memory by avoiding keeping additional copies of
the histograms on the secondary table share and avoids the type of lock
order violation causing the bug.

Change-Id: I36c22d217837a5c6e3e21151c9d1b353cdd86f77
---
 .../r/histogram_deadlock.result               | 18 +++++
 .../t/histogram_deadlock.test                 | 34 +++++++++
 sql/dd_table_share.cc                         |  2 +-
 sql/handler.h              
```

### File: `mysql-test/suite/secondary_engine/r/histogram_deadlock.result`

**Changed lines:**
```diff
+#
+# Bug#36186180 Updating histograms on offloaded tables can deadlock
+#
+CREATE TABLE t1(x INT) SECONDARY_ENGINE MOCK;
+INSERT INTO t1 VALUES (1), (2), (3);
+ALTER TABLE t1 SECONDARY_LOAD;
+connect  con1,localhost,root;
+SET DEBUG_SYNC="histogram_update_mdl_acquired SIGNAL histogram_update_ongoing WAIT_FOR secondary_engine_share_open_in_progress";
+ANALYZE TABLE t1 UPDATE HISTOGRAM ON x;
+connection default;
+SET DEBUG_SYNC="now WAIT_FOR histogram_update_ongoing";
+SET DEBUG_SYNC="table_share_open_in_progress SIGNAL secondary_engine_share_open_in_progress";
+SELECT * FROM t1;
+x
+connection con1;
+Table	Op	Msg_type	Msg_text
+test.t1	histogram	status	Histogram statistics created for column 'x'.
+DROP TABLE t1;
```

### File: `mysql-test/suite/secondary_engine/t/histogram_deadlock.test`

**Changed lines:**
```diff
+--source include/have_debug_sync.inc
+--disable_query_log
+eval INSTALL PLUGIN mock SONAME '$MOCK_PLUGIN';
+--enable_query_log
+
+--echo #
+--echo # Bug#36186180 Updating histograms on offloaded tables can deadlock
+--echo #
+
+CREATE TABLE t1(x INT) SECONDARY_ENGINE MOCK;
+INSERT INTO t1 VALUES (1), (2), (3);
+ALTER TABLE t1 SECONDARY_LOAD;
+
+--enable_connect_log
+--connect (con1,localhost,root)
+SET DEBUG_SYNC="histogram_update_mdl_acquired SIGNAL histogram_update_ongoing WAIT_FOR secondary_engine_share_open_in_progress";
+--send ANALYZE TABLE t1 UPDATE HISTOGRAM ON x
+
+--connection default
+SET DEBUG_SYNC="now WAIT_FOR histogram_update_ongoing";
+SET DEBUG_SYNC="table_share_open_in_progress SIGNAL secondary_engine_share_open_in_progress";
+# Without the fix this query will deadlock because it gets stuck waiting for UPDATE HISTOGRAM
+# to release histogram MDL while opening the secondary share, and at the same time the histogram update
+# is stuck waiting for the secondary share to be opened.
+SELECT * FROM t1;
+
+--connection con1
+--reap;
+
+DROP TABLE t1;
+
+--disable_query_log
+UNINSTALL PLUGIN mock;
+--enable_query_log
```

### File: `sql/dd_table_share.cc`

**Changed lines:**
```diff
-  if (share->tmp_table == NO_TMP_TABLE) {
+  if (share->tmp_table == NO_TMP_TABLE && share->is_primary_engine()) {
```

### File: `sql/handler.h`

**Changed lines:**
```diff
+  const TABLE *get_table() const { return table; }
```

### File: `sql/histograms/histogram.cc`

**Changed lines:**
```diff
-  // If the table has a shadow copy in a secondary engine we must retrieve the
-  // TABLE_SHARE for the secondary engine as well.
-  TABLE_SHARE *secondary_share = nullptr;
-  if (share->has_secondary_engine()) {
-    mysql_mutex_lock(&LOCK_open);
-    std::string secondary_key =
-        create_table_def_key_secondary(table->db, table->table_name);
-    secondary_share = get_table_share(
-        thd, table->db, table->table_name, secondary_key.c_str(),
-        secondary_key.length(), /*open_view=*/false, /*open_secondary=*/true);
-    mysql_mutex_unlock(&LOCK_open);
-  }
-  if (share->has_secondary_engine() && secondary_share == nullptr) return true;
-
-  auto share_guard = create_scope_guard([secondary_share]() {
-    if (secondary_share != nullptr) {
-      mysql_mutex_lock(&LOCK_open);
-      release_table_share(secondary_share);
-      mysql_mutex_unlock(&LOCK_open);
-    }
-  });
-
-  // Create Table_histograms objects for the primary and secondary share (if it
-  // exists) together with scope guards to clean up in case of failure.
-  Table_histograms *table_histograms_secondary = nullptr;
-  if (secondary_share != nullptr) {
-    table_histograms_secondary =
-        Table_histograms::create(key_memory_table_share);
-    if (table_histograms_secondary == nullptr) return true;
-  }
-
-  auto table_histograms_secondary_guard =
-      create_scope_guard([table_histograms_secondary]() {
-        if (table_histograms_secondary != nullptr) {
-          table_histograms_secondary->destroy();
-        }
-      });
-
-  // TABLE_SHARE.
+  // set of table_histograms that is to be inserted into the TABLE_SHARE.
-    if (histogram != nullptr) {
-      if (table_histograms->insert_histogram(field->field_index(), histogram)) {
-        return true;
-      }
-      if (table_histograms_secondary &&
-          table_histograms_secondary->insert_histogram(field->field_index(),
-                                                       histogram)) {
-        return true;
-      }
+    if (histogram != nullptr &&
... (truncated)
```

### File: `sql/histograms/histogram.h`

**Changed lines:**
```diff
-  snapshot in the Table_histograms_collection on the TABLE_SHARE. If the table
-  has a secondary engine we also insert a new snapshot on the secondary share.
+  snapshot in the Table_histograms_collection on the TABLE_SHARE.
-  @return False on success. Returns true if an error occurred in which case it
-  can have happened that none of the shares were updated, or that only one of
-  the shares (primary and secondary) were updated, even though we intended to
-  update both. In other words if this function returns true we do not know to
-  what extent the share(s) reflect the dictionary state.
+  @return False on success. Returns true if an error occurred in which case the
+  TABLE_SHARE will not have been updated.
```

### File: `sql/histograms/table_histograms.h`

**Changed lines:**
```diff
+-- insert() in histogram.cc:update_share_histograms(): protected by LOCK_open.
```

### File: `sql/sql_admin.cc`

**Changed lines:**
```diff
+  DEBUG_SYNC(thd, "histogram_update_mdl_acquired");
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
+  DEBUG_SYNC(thd, "table_share_open_in_progress");
-        non-temporary tables, since temporary tables have share->m_histograms
-        set to nullptr.
+        non-temporary and primary engine tables. When these conditions are not
+        met m_histograms is nullptr.
```

### File: `sql/table.cc`

**Changed lines:**
```diff
-  if (histograms == nullptr) return nullptr;
-  return histograms->find_histogram(field_index);
+  const handler *primary = get_primary_handler();
+  if (primary == nullptr) return nullptr;
+  const TABLE *table = primary->get_table();
+  if (table == nullptr || table->histograms == nullptr) return nullptr;
+  return table->histograms->find_histogram(field_index);
```

### File: `sql/table.h`

**Changed lines:**
```diff
+    @note If this is called on a TABLE object that belongs to a secondary
+    engine, it will take a round-trip through the handler in order to obtain the
+    histogram from the TABLE object associated with the primary engine. This is
+    done to avoid storing histograms on both the primary and secondary
+    TABLE_SHARE.
+
```
