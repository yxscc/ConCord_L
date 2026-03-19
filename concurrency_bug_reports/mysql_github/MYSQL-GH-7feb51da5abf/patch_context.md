# Patch Context: MYSQL-GH-7feb51da5abf

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7feb51da5abfc449eae851095d349c40b671fd05

### Commit Message
```
[PATCH] Bug#51377      Crash in information_schema / processlist on
 concurrent DDL workload     the fill_schema_processlist function accesses
 THD::query() without proper protection     so the parallel thread killing can
 lead to access to the freed meemory.

per-file comments:
  sql/sql_load.cc
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload
    the THD::set_query_inner() call needs to be protected.
    But here we don't need to change the original thd->query() at all.
  sql/sql_show.cc
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload
    protect the THD::query() access with the THD::LOCK_thd_data mutex.
---
 sql/sql_load.cc | 8 +++-----
 sql/sql_show.cc | 3 +++
 2 files changed, 6 insertions(+), 5 deletions(-)
```

### File: `sql/sql_load.cc`

**Changed lines:**
```diff
-  thd->set_query_inner(load_data_query, end - load_data_query);
-
-    e(thd, thd->query(), thd->query_length(),
-      (uint) ((char*) fname_start - (char*) thd->query() - 1),
-      (uint) ((char*) fname_end - (char*) thd->query()),
+    e(thd, load_data_query, end-load_data_query,
+      (uint) ((char*) fname_start - load_data_query - 1),
+      (uint) ((char*) fname_end - load_data_query),
```

### File: `sql/sql_show.cc`

**Changed lines:**
```diff
+      /* Lock THD mutex that protects its data when looking at it. */
+      pthread_mutex_lock(&tmp->LOCK_thd_data);
+      pthread_mutex_unlock(&tmp->LOCK_thd_data);
```
