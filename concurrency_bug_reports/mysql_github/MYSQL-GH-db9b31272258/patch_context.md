# Patch Context: MYSQL-GH-db9b31272258

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/db9b31272258bd8f308d2b7eef893b277f072f2a

### Commit Message
```
[PATCH] Bug #36163502  Performance schema counter increments make
            parallel index create slow

Symptom:
Adding indexes using Parallel Index Builder are much slower
when PFS is turned on (which it is by default).

Root cause:
- A single call to Alter_stage::inc() is causing a huge
  performance impact.
- There are race conditions in Alter_stage class.

Fix:
- Caches the amount of rows fetched and reports it periodically,
  based on number of records per page.
- Add mutex to the Alter_stage class.

Change-Id: Id72b63067377f77741c2e96994495c27708dd162
---
 storage/innobase/ddl/ddl0builder.cc   |  16 ++-
 storage/innobase/ddl/ddl0par-scan.cc  |  11 +-
 storage/innobase/handler/ha_innodb.cc |   1 +
 storage/innobase/include/sync0sync.h  |   1 +
 storage/innobase/include/sync0types.h |   3 +
 storage/innobase/include/ut0stage.h   | 154 +++++++++++++++-----------
 storage/innobase/sync/sync0debug.cc   |   4 +
 storage/innobase/sync/sync0sync.cc    |   1 +
 8 files changed, 120 insertions(+), 71 deletions(-)
```

### File: `storage/innobase/ddl/ddl0builder.cc`

**Changed lines:**
```diff
-  ~File_cursor() override = default;
+  ~File_cursor() override;
+  /** Number of rows that were fetched but not yet reported to the PFS. */
+  uint64_t m_processed_rows_to_report{};
+
+File_cursor::~File_cursor() {
+  if (m_processed_rows_to_report > 0) {
+    m_stage->inc_progress_if_needed(m_processed_rows_to_report, true);
+  }
+}
+
-    m_stage->inc(1);
+    m_processed_rows_to_report++;
+    m_stage->inc_progress_if_needed(m_processed_rows_to_report);
-  if (unlikely(err != DB_END_OF_INDEX)) {
+  if (likely(err != DB_END_OF_INDEX)) {
```

### File: `storage/innobase/ddl/ddl0par-scan.cc`

**Changed lines:**
```diff
-
-      if (builder->stage() != nullptr) {
-        builder->stage()->end_phase_read_pk();
-      }
+  /* We completed reading the PK, now we can call its end
+  in order to calculate metrics based on it. */
+  for (auto &builder : builders) {
+    if (builder->stage() != nullptr) {
+      builder->stage()->end_phase_read_pk();
+    }
+  }
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+    PSI_MUTEX_KEY(alter_stage_mutex, 0, 0, PSI_DOCUMENT_ME),
```

### File: `storage/innobase/include/sync0sync.h`

**Changed lines:**
```diff
+extern mysql_pfs_key_t alter_stage_mutex_key;
```

### File: `storage/innobase/include/sync0types.h`

**Changed lines:**
```diff
+  SYNC_ALTER_STAGE,
+
+  LATCH_ID_ALTER_STAGE,
```

### File: `storage/innobase/include/ut0stage.h`

**Changed lines:**
```diff
-    inc() // once per page read
+    inc(1) // once per page read
-      inc() // once per record sorted
+      inc(1) // once per every m_recs_req_for_prog records sorted
-      inc() // once per record inserted
+      inc(1) // once per every m_recs_req_for_prog records inserted
-      : m_pk(pk), m_cur_phase(NOT_STARTED) {}
+      : m_pk(pk), m_recs_req_for_prog(1), m_cur_phase(NOT_STARTED) {}
-  to get the progress as even as possible. */
-  void n_pk_recs_inc();
-
-  /** See simple increment version above.
-  @param[in] n Number fo records read so far. */
-  void n_pk_recs_inc(uint64_t n);
+  to get the progress as even as possible.
+  @param[in] n Number of new records to report. */
+  void n_pk_recs_inc(uint64_t n = 1);
+  /** Increment the progress if we have crossed the threshold
+  for unreported records, or if it is the last report.
+  @param[in, out]    unreported_recs  Number of records not updated to
+                                      Alter_stage up till now.
+                                      After reporting sets itself to 0.
+  @param[in]         is_last_report   if true, update the status irrespective
+                                      of number of unreported_recs.
+  */
+  void inc_progress_if_needed(uint64_t &unreported_recs,
+                              bool is_last_report = false);
+
+  /** Check whether we have seen enough records to increment the progress.
+  @param[in]    inc_val this many units processed up til now
+  @return true, if we have seen records as much to increment the progress. */
+  bool should_inc_progress(uint64_t inc_val) const;
+
-  /** Collection of previous stages. */
+  /** Collection of all [previous + current] stages.
+  Can only be modified between stages. */
+  /** Mutex required to update values for m_n_pk_pages
+  and m_n_flush_pages.
+  We also use this mutex for reestimating & updating the progress,
+  as it is done parallelly by multiple threads.*/
+  IB_mutex m_mutex{LATCH_ID_ALTER_STAGE};
+
-  /** Number of leaf pages in the primary key. */
+  /** Number of leaf pages in the primary key. Protected by m_mutex. */
-  /** Estimated number of records per page in the primary key. */
+  /** Estimated number of records per page in the primary key.
+  Can only be modified between stages. */
-  /** Number of indexes that are being added. */
+  /** Number of records for which we increment the progress.
+  For READ_PK phase 1
... (truncated)
```

### File: `storage/innobase/sync/sync0debug.cc`

**Changed lines:**
```diff
+  LEVEL_MAP_INSERT(SYNC_ALTER_STAGE);
+    case SYNC_ALTER_STAGE:
+  LATCH_ADD_MUTEX(ALTER_STAGE, SYNC_ALTER_STAGE, alter_stage_mutex_key);
+
```

### File: `storage/innobase/sync/sync0sync.cc`

**Changed lines:**
```diff
+mysql_pfs_key_t alter_stage_mutex_key;
```
