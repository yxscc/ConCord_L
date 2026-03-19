# Patch Context: MYSQL-GH-e39445765e3d

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e39445765e3d0a1fcbde7d7dda34fce1981bad7b

### Commit Message
```
[PATCH] Bug#29901036 SCHEMA SYNCHRONIZATION SHOULD CLEAR THD WARNINGS
 AND ERRORS AFTER FAILURE

PROBLEM
=======
Failure handling in schema synchronization involves pushing warnings/errors
to the binlog thread. The schema synchronization is also retried in case of
certain failures which could lead to an accumulation of warnings in the
binlog thread.

FIX
===
Clear warnings and errors after each attempt of schema synchronization.

Change-Id: I3247713d0c97c611111038224ed95b0f7c8a6d92
---
 storage/ndb/plugin/ha_ndbcluster_binlog.cc | 122 ++++++++-------------
 1 file changed, 45 insertions(+), 77 deletions(-)
```

### File: `storage/ndb/plugin/ha_ndbcluster_binlog.cc`

**Changed lines:**
```diff
-  /**
-     @brief Clear conditions accumulated in THD
-
-     @note This function should be used after calling functions that report
-     detailed failure information by both writing to log as well as push as
-     warnings when they fail.
-  */
-  void clear_THD_conditions() const {
-    // Remove the THD conditions
-    m_thd->get_stmt_da()->reset_diagnostics_area();
-    m_thd->get_stmt_da()->reset_condition_info(m_thd);
-  }
-
-  /**
-     @brief Log conditions accumulated in THD and then clear conditions.
-
-     @note This function should be used after calling functions
-     that report detailed failure information as warnings when
-     they fail.
-  */
-  void log_and_clear_THD_conditions() const {
-    // Print THD's list of warnings to error log
-    Diagnostics_area::Sql_condition_iterator it(
-        m_thd->get_stmt_da()->sql_conditions());
-
-    const Sql_condition *err;
-    while ((err = it++)) {
-      ndb_log_warning("Got error '%d: %s'", err->mysql_errno(),
-                      err->message_text());
-    }
-    clear_THD_conditions();
-  }
-
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-        log_and_clear_THD_conditions();
+        log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-      clear_THD_conditions();
+      clear_thd_conditions(m_thd);
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::ERROR);
-      log_and_clear_THD_conditions();
+      log_and_clear_thd_conditions(m_thd, condition_logging_level::WARNING);
-      log_and_clear_THD_conditions();
... (truncated)
```
