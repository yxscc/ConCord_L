# Patch Context: MYSQL-GH-c234b22d8ea8

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c234b22d8ea8d0a50b05eff5ee14aa64a9d9707f

### Commit Message
```
[PATCH] Bug#35200385 The parallel tablespace scan in 8.0 doesn't work
 as expected

Problem:
Validate_files::validate opens ibd files in multiple threads, but
this file operation is protected using a mutex, which is originally
used for protecting access to in-memory data structures during
validation. This is unnecessary, as each thread can freely open a
separate ibd file.

Solution:
Narrow down the scope protected with said mutex, making sure that
the ibd files are checked outside that scope
The mutex now only used when accessing the vector of moved
tablespaces.

Change-Id: I094ec539b230efa07c7c2757407160e698e38c0c
---
 storage/innobase/fil/fil0fil.cc       | 81 ++++++++++++++-------------
 storage/innobase/handler/ha_innodb.cc | 25 +++------
 storage/innobase/include/log0recv.h   |  4 +-
 storage/innobase/log/log0recv.cc      | 35 ++++--------
 4 files changed, 66 insertions(+), 79 deletions(-)
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
+    std::lock_guard guard(m_moved_mutex);
+  /** Mutex protecting the list of relocated tablespaces */
+  std::mutex m_moved_mutex;
+
-  ut_ad(recv_recovery_is_on() || Log_DDL::is_in_recovery());
-
-  const auto result = get_scanned_filename_by_space_id(space_id);
+  const bool is_known =
+      get_scanned_filename_by_space_id(space_id).second != nullptr;
-    const auto &end = recv_sys->deleted.end();
-    const auto &it = recv_sys->deleted.find(space_id);
-
-    if (result.second == nullptr) {
-      /* If it wasn't deleted after finding it on disk then
-      we tag it as missing. */
-
-      if (it == end) {
+    /* Simple consistency checks */
+    if (is_known) {
+      /* It could only be in missing_ids if it was added here earlier,
+      because get_scanned_filename_by_space_id has not found it. But it
+      could not be a known space_id now, it would mean something went
+      quite wrong. */
+      ut_a(!recv_sys->missing_ids.contains(space_id));
+
+      /* Every time a space_id is marked deleted, the path
+      is also removed from m_dirs. */
+      ut_a(!recv_sys->deleted.contains(space_id));
+    } else {
+      /* Should belong to exactly one of `deleted` or `missing_ids`, as whenever
+      adding to deleted we remove from missing_ids, and
+      we add to missing_ids only if it's not in deleted. */
+      if (recv_sys->deleted.contains(space_id)) {
+        ut_a(!recv_sys->missing_ids.contains(space_id));
+      } else {
-
-      return false;
-
-    /* Check that it wasn't deleted. */
-
-    return (it == end);
+  } else {
+    ut_a(Log_DDL::is_in_recovery());
-  return (result.second != nullptr);
+  return is_known;
+  ut_a(!recv_recovery_is_on());
-  /* Single threaded code, no need to acquire mutex. */
-  const auto &end = recv_sys->deleted.end();
-  const auto &it = recv_sys->deleted.find(space_id);
-    /* If it wasn't deleted during redo apply, we tag it as missing. */
... (truncated)
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-      : m_mutex(),
-        m_space_max_id(),
+      : m_space_max_id(),
-  /** Mutex protecting the parallel check. */
-  std::mutex m_mutex;
-
-  space_id_t m_space_max_id;
+  std::atomic<space_id_t> m_space_max_id;
-    {
-      std::lock_guard<std::mutex> guard(m_mutex);
-
-      if (!dict_sys_t::is_reserved(space_id) && space_id > m_space_max_id) {
-        /* Currently try to find the max space_id only.
-        It should be able to reuse the deleted smaller ones later */
-        m_space_max_id = space_id;
-      }
+    if (!dict_sys_t::is_reserved(space_id)) {
+      /* Currently try to find the max space_id only.
+      It should be able to reuse the deleted smaller ones later */
+      auto current_max = m_space_max_id.load();
+      while (current_max < space_id &&
+             !m_space_max_id.compare_exchange_weak(current_max, space_id))
+        ;
-    std::lock_guard<std::mutex> guard(m_mutex);
-
```

### File: `storage/innobase/include/log0recv.h`

**Changed lines:**
```diff
-#include <set>
+#include <unordered_set>
-  using Missing_Ids = std::set<space_id_t>;
+  using Missing_Ids = std::unordered_set<space_id_t>;
```

### File: `storage/innobase/log/log0recv.cc`

**Changed lines:**
```diff
-      if (recv_recovery_on) {
+      if (recv_recovery_on
-        if (space_id == TRX_SYS_SPACE ||
-            fil_tablespace_lookup_for_recovery(space_id)) {
-#endif /* !UNIV_HOTBACKUP */
-
-          recv_add_to_hash_table(type, space_id, page_no, body, ptr + len,
-                                 old_lsn, recv_sys->recovered_lsn);
-
-#ifndef UNIV_HOTBACKUP
-        } else {
-          recv_sys->missing_ids.insert(space_id);
-        }
+          && (space_id == TRX_SYS_SPACE ||
+              fil_tablespace_lookup_for_recovery(space_id))
+      ) {
+        recv_add_to_hash_table(type, space_id, page_no, body, ptr + len,
+                               old_lsn, recv_sys->recovered_lsn);
-        if (recv_recovery_on) {
+        if (recv_recovery_on
-          if (space_id == TRX_SYS_SPACE ||
-              fil_tablespace_lookup_for_recovery(space_id)) {
+            && (space_id == TRX_SYS_SPACE ||
+                fil_tablespace_lookup_for_recovery(space_id))
+        ) {
-            recv_add_to_hash_table(type, space_id, page_no, body, ptr + len,
-                                   old_lsn, new_recovered_lsn);
-
-#ifndef UNIV_HOTBACKUP
-          } else {
-            recv_sys->missing_ids.insert(space_id);
-          }
-#endif /* !UNIV_HOTBACKUP */
+          recv_add_to_hash_table(type, space_id, page_no, body, ptr + len,
+                                 old_lsn, new_recovered_lsn);
```
