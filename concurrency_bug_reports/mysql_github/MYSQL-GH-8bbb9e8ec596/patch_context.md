# Patch Context: MYSQL-GH-8bbb9e8ec596

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8bbb9e8ec596d885a70008ee1f03cd4b92ee4557

### Commit Message
```
[PATCH] Implement WL#5674 InnoDB: report all deadlocks (Bug#1784)

Bug#1784 ability to log details on all deadlocks

When InnoDB encounters a deadlock it prints the information to a
dedicated file. Later when SHOW ENGINE INNODB STATUS is called, it
reads the data from this file and sends it to the user.

When a new deadlock occurs, the dedicated file is rewind(3)ed and the
information about the new deadlock is printed into it.

The implementation of this WorkLog simply duplicates what is
printed into the dedicated file into stderr.

A new configuration parameter is added --innodb-print-all-deadlocks (off
by default) which when enabled causes the deadlock info to be printed to
stderr.

Approved by:	Jimmy (rb://533)
---
 storage/innobase/handler/ha_innodb.cc |   6 +
 storage/innobase/include/srv0srv.h    |   3 +
 storage/innobase/lock/lock0lock.c     | 157 +++++++++++++++++---------
 storage/innobase/srv/srv0srv.c        |   3 +
 4 files changed, 116 insertions(+), 53 deletions(-)
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+static MYSQL_SYSVAR_BOOL(print_all_deadlocks, srv_print_all_deadlocks,
+  PLUGIN_VAR_OPCMDARG,
+  "Print all deadlocks to MySQL error log (off by default)",
+  NULL, NULL, FALSE);
+
+  MYSQL_SYSVAR(print_all_deadlocks),
```

### File: `storage/innobase/include/srv0srv.h`

**Changed lines:**
```diff
+/* print all user-level transactions deadlocks to mysqld stderr */
+extern my_bool srv_print_all_deadlocks;
+
```

### File: `storage/innobase/lock/lock0lock.c`

**Changed lines:**
```diff
+/*********************************************************************//**
+rewind(3) the file used for storing the latest detected deadlock and
+print a heading message to stderr if printing of all deadlocks to stderr
+is enabled. */
+UNIV_INLINE
+void
+lock_deadlock_start_print()
+/*=======================*/
+{
+	rewind(lock_latest_err_file);
+	ut_print_timestamp(lock_latest_err_file);
+
+	if (srv_print_all_deadlocks) {
+		fprintf(stderr, "InnoDB: transactions deadlock detected, "
+			"dumping detailed information.\n");
+		ut_print_timestamp(stderr);
+	}
+}
+
+/*********************************************************************//**
+Print a message to the deadlock file and possibly to stderr. */
+UNIV_INLINE
+void
+lock_deadlock_fputs(
+/*================*/
+	const char*	msg)	/*!< in: message to print */
+{
+	fputs(msg, lock_latest_err_file);
+
+	if (srv_print_all_deadlocks) {
+		fputs(msg, stderr);
+	}
+}
+
+/*********************************************************************//**
+Print transaction data to the deadlock file and possibly to stderr. */
+UNIV_INLINE
+void
+lock_deadlock_trx_print(
+/*====================*/
+	trx_t*	trx,		/*!< in: transaction */
+	ulint	max_query_len)	/*!< in: max query length to print, or 0 to
+				use the default max length */
+{
+	trx_print(lock_latest_err_file, trx, max_query_len);
+
+	if (srv_print_all_deadlocks) {
+		trx_print(stderr, trx, max_query_len);
+	}
+}
... (truncated)
```

### File: `storage/innobase/srv/srv0srv.c`

**Changed lines:**
```diff
+/* print all user-level transactions deadlocks to mysqld stderr */
+UNIV_INTERN my_bool	srv_print_all_deadlocks = FALSE;
+
```
