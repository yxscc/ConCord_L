# Patch Context: MYSQL-GH-3fe0378ecb5e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3fe0378ecb5eb693e54b656196767f7dbe08fb0b

### Commit Message
```
[PATCH] BUG#37331118 Applier prepare error retry [compare_error]

The replication applier normally retries temporary errors occurring
while applying transactions. Such retry logic is not performed for
transactions containing row events where the STMT_END_F flag is missing.
For such events, the statement will instead be committed as an
additional step while applying the subsequent COMMIT query event when it
is detected that there are still locked tables. When committing the
statement, temporary errors are not handled properly.

This second patch fixes the handling of statement commit failure to
compare the returned error code in the same way as other failures. This
means that rather than attempting to commit the entire transaction (and
encountering an error indicating it has been rolled back), the applier
will now report the error and properly retry it as many times as
configured by the transaction retry settings.
In addition, the failure analysis capabilities are improved by extending
the error reporting to include all the warnings from the failed
statement commit, this is done in the same format and style as when
failing to apply row log events.

The effect of this change can be seen in the test implemented by the
prior patch:
 - the error code that stops replication is now the error from failing
   to commit the statement. Its also the same error code as when
   same error occurs without missing STMT_END_F.
 - the transaction retry attempt counter shows that the transaction was
   retried several times.

Each retry attempt output two lines to the MySQL Server log files, first
line indicates that error occured when committing statement and includes
all warnings, the second line only contains the actual error:
  <date> [Warning] [MY-010584] [Repl] Replica SQL for channel '':
    Worker 1 failed executing transaction 'ANONYMOUS' at source log
    binlog.000002, end_log_pos 711; Error in cleaning up after an event
    preceding the commit;  Got temporary error 266 'Ti
```

### File: `mysql-test/suite/ndb_rpl/r/mta_prepare_error_retry.result`

**Changed lines:**
```diff
-include/rpl/wait_for_applier_error.inc [errno=1180]
+include/rpl/wait_for_applier_error.inc [errno=1205]
-LAST_ERROR_NUMBER	1180
-LAST_ERROR_MESSAGE	Worker NNN failed executing transaction 'ANONYMOUS' at source log master-bin.000002, end_log_pos NNN; Error 'Got error 125 - 'Transaction has been rolled back' during COMMIT' on query. Default database: ''. Query: 'COMMIT'
-APPLYING_TRANSACTION_RETRIES_COUNT	0
+LAST_ERROR_NUMBER	1205
+LAST_ERROR_MESSAGE	Worker NNN failed executing transaction 'ANONYMOUS' at source log master-bin.000002, end_log_pos NNN; Lock wait timeout exceeded; try restarting transaction
+APPLYING_TRANSACTION_RETRIES_COUNT	3
-LAST_ERROR_NUMBER	1180
+LAST_ERROR_NUMBER	1205
```

### File: `mysql-test/suite/ndb_rpl/t/mta_prepare_error_retry.test`

**Changed lines:**
```diff
-let $slave_sql_errno= 1180;
+let $slave_sql_errno= 1205;
```

### File: `sql/log_event.cc`

**Changed lines:**
```diff
-  int expected_error, actual_error = 0;
+  DBUG_EXECUTE_IF("simulate_error_in_ddl", error_code = 1051;);
+  const int expected_error = error_code;
+  int actual_error = 0;
+      char buff[MAX_SLAVE_ERRMSG]{0};
+      const char *buff_end = buff + sizeof(buff);
+      char *slider = buff;
+      Diagnostics_area::Sql_condition_iterator it =
+          thd->get_stmt_da()->sql_conditions();
+      for (const Sql_condition *err = it++;
+           err != nullptr && slider < buff_end - 1; err = it++) {
+        slider += snprintf(slider, buff_end - slider, " %s, Error_code: %d;",
+                           err->message_text(), err->mysql_errno());
+      }
-          "the group log file/position: %s %s",
+          "%s the group log file/position: %s %s",
+          buff,
+      goto compare_errors;
-    DBUG_EXECUTE_IF("simulate_error_in_ddl", error_code = 1051;);
-
-    if (ignored_error_code((expected_error = error_code)) ||
+    if (ignored_error_code((expected_error)) ||
```
