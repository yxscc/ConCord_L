# Patch Context: MYSQL-GH-f3c109b55c96

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f3c109b55c96f48620cad778817c0997d9f05705

### Commit Message
```
[PATCH] Problem ------- The transaction dependency writeset history
 map doesn't have protection from concurrent access.

Analysis
--------
This is because we are not locking m_writeset_history by
LOCK_slave_trans_dep_tracker at all places wherever it is
accessed whereas the same object is getting locked while
clearing the history map.

Fix
---
The Writeset_history::m_writeset_history is now guarded by
LOCK_slave_trans_dep_tracker where ever it is accessed and
this protects concurrent update on Writeset_history::
m_writeset_history.

Note : This bug fix also protects m_opt_tracking_mode variable
       explicitly using atomics.

RB#24250
---
 .../binlog_writeset_history_protection.result | 15 ++++
 .../t/binlog_writeset_history_protection.test | 81 +++++++++++++++++++
 sql/binlog.cc                                 |  5 +-
 sql/mysqld.cc                                 | 14 +++-
 sql/mysqld.h                                  |  7 +-
 sql/rpl_trx_tracking.cc                       |  8 +-
 sql/rpl_trx_tracking.h                        |  7 +-
 sql/sys_vars.cc                               | 15 +++-
 8 files changed, 140 insertions(+), 12 deletions(-)
 create mode 100644 mysql-test/suite/binlog/r/binlog_writeset_history_protection.result
 create mode 100644 mysql-test/suite/binlog/t/binlog_writeset_history_protection.test
```

### File: `mysql-test/suite/binlog/r/binlog_writeset_history_protection.result`

**Changed lines:**
```diff
+CREATE TABLE t1 (i INT PRIMARY KEY);
+SET GLOBAL TRANSACTION_WRITE_SET_EXTRACTION = 'XXHASH64';
+SET GLOBAL BINLOG_TRANSACTION_DEPENDENCY_TRACKING = WRITESET;
+BEGIN;
+INSERT INTO t1 VALUES(1);
+SET DEBUG_SYNC="wait_in_get_dependency SIGNAL dep_tracker WAIT_FOR go_ahead_dml";
+commit;
+SET DEBUG_SYNC= "now WAIT_FOR dep_tracker";
+SET GLOBAL BINLOG_TRANSACTION_DEPENDENCY_TRACKING=WRITESET_SESSION;
+include/assert.inc [con2 is waiting for LOCK_slave_trans_dep_tracker.]
+SET DEBUG_SYNC="now SIGNAL go_ahead_dml";
+SET GLOBAL BINLOG_TRANSACTION_DEPENDENCY_TRACKING= TRACKING_MODE;
+SET GLOBAL TRANSACTION_WRITE_SET_EXTRACTION= EXTRACTION_ALG;
+SET DEBUG_SYNC="RESET";
+DROP TABLE t1;
```

### File: `mysql-test/suite/binlog/t/binlog_writeset_history_protection.test`

**Changed lines:**
```diff
+#=== Purpose ===
+#
+# This test verifies that the transaction dependency writeset
+# history map has protection from concurrent access.
+#
+# === Implementation ===
+#
+# 1. Do a DML on server such that it writes the GTID in the binlog and then halt
+#    the thread in get_dependency function using debug sync utility.
+# 2. Execute 'set global binlog_transaction_dependency_tracking=WRITESET or
+#    WRITESET_SESSION'.
+# 3. Verify that the thread in step 2 waits until LOCK_slave_trans_dep_tracker
+#    lock is released by the thread in step 1.
+#
+# === References ===
+#
+# Bug#29719364 THE BUGFIX FOR BUG#28511326 SEEMS INCORRECT
+#
+# This test case is binlog_format agnostic
+--source include/have_binlog_format_row.inc
+# This test case uses debug_sync
+--source include/have_debug.inc
+--source include/have_debug_sync.inc
+CREATE TABLE t1 (i INT PRIMARY KEY);
+
+# Save the current tracking mode and extraction algorithm.
+--let $old_trx_tracker = `SELECT @@GLOBAL.BINLOG_TRANSACTION_DEPENDENCY_TRACKING`
+--let $old_trx_write_set_extraction = `SELECT @@GLOBAL.TRANSACTION_WRITE_SET_EXTRACTION`
+
+# Set the global transaction extraction algorithm and tracking mode.
+SET GLOBAL TRANSACTION_WRITE_SET_EXTRACTION = 'XXHASH64';
+SET GLOBAL BINLOG_TRANSACTION_DEPENDENCY_TRACKING = WRITESET;
+
+--connect(con1,localhost,root,,)
+--connect(con2,localhost,root,,)
+
+# Do a DML such that it writes GTID and calls
+# get_dependency to update writeset history map.
+--connection con1
+BEGIN;
+INSERT INTO t1 VALUES(1);
+SET DEBUG_SYNC="wait_in_get_dependency SIGNAL dep_tracker WAIT_FOR go_ahead_dml";
+--send commit
+
+# Set transaction dependency tracking mode to writeset
+# so that it clears the writeset history.
+--connection con2
+--let $thread_id = `SELECT THREAD_ID FROM performance_schema.threads WHERE PROCESSLIST_ID =CONNECTION_ID()`
+SET DEBUG_SYNC= "now WAIT_FOR dep_tracker";
+--send SET GLOBAL BINLOG_TRANSACTION_DEPENDENCY_TRACKING=WRITESET_SESSION
... (truncated)
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2009, 2020, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2009, 2020, Oracle and/or its affiliates.
+  mysql_mutex_lock(&LOCK_slave_trans_dep_tracker);
+  mysql_mutex_unlock(&LOCK_slave_trans_dep_tracker);
+
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2000, 2019, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2000, 2020, Oracle and/or its affiliates.
-
+  /*
+    We set the atomic field m_opt_tracking_mode to the value of the sysvar
+    variable m_opt_tracking_mode_value here, as it now has the user given
+    value.
+  */
+  set_mysqld_opt_tracking_mode();
+void set_mysqld_opt_tracking_mode()
+{
+  my_atomic_store64(&mysql_bin_log.m_dependency_tracker.m_opt_tracking_mode,
+  mysql_bin_log.m_dependency_tracker.m_opt_tracking_mode_value);
+}
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-/* Copyright (c) 2010, 2020, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2010, 2020, Oracle and/or its affiliates.
+/**
+  Set m_opt_tracking_mode with a user given value associated with sysvar.
+*/
+void set_mysqld_opt_tracking_mode();
+
```

### File: `sql/rpl_trx_tracking.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2018, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2018, 2020, Oracle and/or its affiliates.
+#include "debug_sync.h"
+  mysql_mutex_lock(&LOCK_slave_trans_dep_tracker);
+    DEBUG_SYNC(thd, "wait_in_get_dependency");
+  mysql_mutex_unlock(&LOCK_slave_trans_dep_tracker);
-  switch(m_opt_tracking_mode)
+  switch(my_atomic_load64(&m_opt_tracking_mode))
```

### File: `sql/rpl_trx_tracking.h`

**Changed lines:**
```diff
-/* Copyright (c) 2018, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2018, 2020, Oracle and/or its affiliates.
-  long m_opt_tracking_mode;
+  int64 m_opt_tracking_mode;
+
+  /* option opt_binlog_transaction_dependency_tracking associated with sysvar */
+  int64 m_opt_tracking_mode_value;
```

### File: `sql/sys_vars.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2009, 2019, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2009, 2020, Oracle and/or its affiliates.
+  /*
+    m_opt_tracking_mode is read and written in an atomic way based
+    on the value of m_opt_tracking_mode_value that is associated
+    with the sys_var variable.
+  */
+    set_mysqld_opt_tracking_mode();
+
-  mysql_bin_log.m_dependency_tracker.tracking_mode_changed();
-  return false;
+    mysql_bin_log.m_dependency_tracker.tracking_mode_changed();
+    return false;
-       GLOBAL_VAR(mysql_bin_log.m_dependency_tracker.m_opt_tracking_mode),
+       GLOBAL_VAR(mysql_bin_log.m_dependency_tracker.m_opt_tracking_mode_value),
```
