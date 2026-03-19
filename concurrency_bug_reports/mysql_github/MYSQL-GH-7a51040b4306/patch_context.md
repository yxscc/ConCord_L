# Patch Context: MYSQL-GH-7a51040b4306

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7a51040b4306b87e92fc3b39ab655e311cb593f6

### Commit Message
```
[PATCH] Bug#14018843 - FAULTY LOGICS IN MTS_DEBUG_CONCURRENT_ACCESS
 HANDLING

Introduced to verify MTS concurrent behavior `mts_debug_concurrent_access'
debug flag was unnecessaliry checked by IO thread which leads to a hang like.

   http://pb2.no.oracle.com/web.py?template=mysql_show_test_failure&search=yes&push_id=3396783&test_id=3400389&test_run=rpl_binlog-debug-big&test_suite=rpl&test_case=rpl_mts_debug

Fixed with excluding other than MTS worker threads
from checking the debug flag.

One-liner fixes suppressing a warning in rpl_filter_tables_not_exist is piggybacked.
---
 mysql-test/suite/rpl/r/rpl_filter_tables_not_exist.result | 1 +
 mysql-test/suite/rpl/t/rpl_filter_tables_not_exist.test   | 1 +
 sql/rpl_info_table.cc                                     | 3 ++-
 3 files changed, 4 insertions(+), 1 deletion(-)
```

### File: `mysql-test/suite/rpl/r/rpl_filter_tables_not_exist.result`

**Changed lines:**
```diff
+call mtr.add_suppression("Unsafe statement written to the binary log using statement format since BINLOG_FORMAT = STATEMENT");
```

### File: `mysql-test/suite/rpl/t/rpl_filter_tables_not_exist.test`

**Changed lines:**
```diff
+call mtr.add_suppression("Unsafe statement written to the binary log using statement format since BINLOG_FORMAT = STATEMENT");
```

### File: `sql/rpl_info_table.cc`

**Changed lines:**
```diff
-      while (mts_debug_concurrent_access < 2 && mts_debug_concurrent_access >  0)
+      while (thd->system_thread == SYSTEM_THREAD_SLAVE_WORKER &&
+             mts_debug_concurrent_access < 2 && mts_debug_concurrent_access >  0)
```
