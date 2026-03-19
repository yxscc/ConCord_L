# Patch Context: MYSQL-GH-139cafb5bf54

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/139cafb5bf5475107d47b0cc3c870e3a1acc5362

### Commit Message
```
[PATCH] WL#13180 Remove function WAIT_UNTIL_SQL_THREAD_AFTER_GTIDS -
 postfix

Fix tests failing on daily-trunk:

- MyISAM tests were fixed to include @@concurrent_insert=0. With
  MyISAM, OK is returned before table locks are released.
  Therefore, different session (executing WAIT_FOR_GTID_SET), may
  not see results from statements executed by the applier thread.
- XA tests were tuned to include wait_until_transaction_prepared
  script; XA RECOVER may not show all prepared transactions even
  if the GTIDs were already externalized.
- 'rpl_read_size' synchronization is done with ignore_gtids_on_sync
  turned on; this is due to the fact that we require relay log
  position to be synchronized in MTA before calculating the number
  of reads

Change-Id: I5b6976c3bfc15b80046945b43a78d76bf8b4a59e
---
 .../rpl_gtid_xa_cmd_do_db_filter.test         |  4 ++
 .../rpl_gtid_xa_cmd_ignore_db_filter.test     |  4 ++
 .../wait_until_transaction_prepared.inc       | 54 +++++++++++++++++++
 .../rpl/r/rpl_auto_increment_myisam.result    |  2 +
 mysql-test/suite/rpl/r/rpl_insert_id.result   |  2 +
 .../suite/rpl/r/rpl_stm_user_variables.result |  2 +
 .../rpl/t/rpl_auto_increment_myisam.test      |  4 ++
 mysql-test/suite/rpl/t/rpl_insert_id.test     |  4 ++
 mysql-test/suite/rpl/t/rpl_read_size.test     |  2 +
 .../suite/rpl/t/rpl_stm_user_variables.test   |  6 +++
 10 files changed, 84 insertions(+)
 create mode 100644 mysql-test/include/wait_until_transaction_prepared.inc
```

### File: `mysql-test/extra/rpl_tests/rpl_gtid_xa_cmd_do_db_filter.test`

**Changed lines:**
```diff
+  # Wait until transaction is in a PREPARED state
+  --let $expected_prepared_xa_count = 1
+  --source include/wait_until_transaction_prepared.inc
+
```

### File: `mysql-test/extra/rpl_tests/rpl_gtid_xa_cmd_ignore_db_filter.test`

**Changed lines:**
```diff
+  # Wait until transaction is in a PREPARED state
+  --let $expected_prepared_xa_count = 1
+  --source include/wait_until_transaction_prepared.inc
+
```

### File: `mysql-test/include/wait_until_transaction_prepared.inc`

**Changed lines:**
```diff
+# include/wait_until_transaction_prepared.inc
+#
+# SUMMARY
+#
+#    Waits until XA transactions are in a PREPARED state
+#
+# USAGE
+#
+#    [--let $expected_prepared_xa_count= 1] # Wait for $prepared_count transactions
+#    [--let $wait_timeout= 30] # Override default 6000 ms with 3000 ms
+#    --source include/wait_until_transaction_prepared.inc
+#
+
+--let $wait_for_prepared_count= 1
+
+if ($expected_prepared_xa_count)
+{
+  --let $wait_for_prepared_count= `SELECT $expected_prepared_xa_count`
+}
+
+let $wait_counter= 60;
+if ($wait_timeout)
+{
+  --let $wait_counter= `SELECT $wait_timeout`
+}
+
+let $success= 0;
+--disable_query_log
+while ($wait_counter)
+{
+  --let $statement = XA RECOVER
+  --let $column = data
+  --source include/get_row_count.inc
+  if($row_count == $wait_for_prepared_count)
+  {
+    --let $success= 1
+    --let $retry_counter= 0
+    --let $wait_counter= 0
+  }
+  if(!$success)
+  {
+    --sleep 0.1
+    --dec $wait_counter
+  }
+}
+--enable_query_log
+if (!$success)
+{
+  --source include/show_rpl_debug_info.inc
+  --echo "Timeout in wait_until_transaction_prepared.inc"
... (truncated)
```

### File: `mysql-test/suite/rpl/r/rpl_auto_increment_myisam.result`

**Changed lines:**
```diff
+SET @@GLOBAL.concurrent_insert = 0;
+SET @@GLOBAL.concurrent_insert = SAVED_CONCURRENT_INSERT;
```

### File: `mysql-test/suite/rpl/r/rpl_insert_id.result`

**Changed lines:**
```diff
+SET @@GLOBAL.concurrent_insert = 0;
+SET @@GLOBAL.concurrent_insert = SAVED_CONCURRENT_INSERT;
```

### File: `mysql-test/suite/rpl/r/rpl_stm_user_variables.result`

**Changed lines:**
```diff
+SET @@GLOBAL.concurrent_insert = 0;
+SET @@GLOBAL.concurrent_insert = SAVED_CONCURRENT_INSERT;
```

### File: `mysql-test/suite/rpl/t/rpl_auto_increment_myisam.test`

**Changed lines:**
```diff
+-- let $saved_concurrent_insert = `SELECT @@GLOBAL.concurrent_insert`
+SET @@GLOBAL.concurrent_insert = 0;
+-- replace_result $saved_concurrent_insert SAVED_CONCURRENT_INSERT
+-- eval SET @@GLOBAL.concurrent_insert = $saved_concurrent_insert
```

### File: `mysql-test/suite/rpl/t/rpl_insert_id.test`

**Changed lines:**
```diff
+-- let $saved_concurrent_insert = `SELECT @@GLOBAL.concurrent_insert`
+SET @@GLOBAL.concurrent_insert = 0;
+-- replace_result $saved_concurrent_insert SAVED_CONCURRENT_INSERT
+-- eval SET @@GLOBAL.concurrent_insert = $saved_concurrent_insert
```

### File: `mysql-test/suite/rpl/t/rpl_read_size.test`

**Changed lines:**
```diff
+  --let $ignore_gtids_on_sync=1
+  --let $ignore_gtids_on_sync=1
```

### File: `mysql-test/suite/rpl/t/rpl_stm_user_variables.test`

**Changed lines:**
```diff
+-- let $saved_concurrent_insert = `SELECT @@GLOBAL.concurrent_insert`
+SET @@GLOBAL.concurrent_insert = 0;
+
+-- replace_result $saved_concurrent_insert SAVED_CONCURRENT_INSERT
+-- eval SET @@GLOBAL.concurrent_insert = $saved_concurrent_insert
+
```
