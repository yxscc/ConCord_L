# Patch Context: MYSQL-GH-fc655e92e646

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/fc655e92e6460da928f03565209a93705ac21dfa

### Commit Message
```
[PATCH] wl#9383 INNODB: ADD AN OPTION TO TURN OFF/ON DEADLOCK CHECKER

Deadlock detection code can be expensive when a lots of threads
wait for the same lock. Sometimes, it is much more efficient to
disable deadlock detection and rely on innodb_lock_wait_timeout
to rollback in case of deadlock.

We add a new global configuration variable innodb_deadlock_detect
to enable or disable deadlock detection, default value is ON.

Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
Reviewed-by: Bin Su         <bin.x.su@oracle.com>
RB: 12873
---
 .../suite/innodb/r/deadlock_detect.result     | 25 ++++++
 .../suite/innodb/t/deadlock_detect.test       | 56 ++++++++++++++
 .../suite/perfschema/r/show_sanity.result     |  2 +
 .../r/innodb_deadlock_detect_basic.result     | 76 ++++++++++++++++++
 .../t/innodb_deadlock_detect_basic.test       | 71 +++++++++++++++++
 storage/innobase/handler/ha_innodb.cc         |  8 ++
 storage/innobase/include/lock0lock.h          |  2 +
 storage/innobase/lock/lock0lock.cc            | 77 ++++++++-----------
 8 files changed, 274 insertions(+), 43 deletions(-)
 create mode 100644 mysql-test/suite/innodb/r/deadlock_detect.result
 create mode 100644 mysql-test/suite/innodb/t/deadlock_detect.test
 create mode 100644 mysql-test/suite/sys_vars/r/innodb_deadlock_detect_basic.result
 create mode 100644 mysql-test/suite/sys_vars/t/innodb_deadlock_detect_basic.test
```

### File: `mysql-test/suite/innodb/r/deadlock_detect.result`

**Changed lines:**
```diff
+SET GLOBAL innodb_deadlock_detect=OFF;
+SET GLOBAL innodb_lock_wait_timeout=2;
+CREATE TABLE t1(
+id	INT,
+PRIMARY KEY(id)
+) ENGINE=InnoDB;
+INSERT INTO t1 VALUES(1), (2), (3);
+BEGIN;
+SELECT * FROM t1 WHERE id = 1 FOR UPDATE;
+id
+1
+BEGIN;
+SELECT * FROM t1 WHERE id = 2 FOR UPDATE;
+id
+2
+SELECT * FROM t1 WHERE id = 1 FOR UPDATE;;
+SELECT * FROM t1 WHERE id = 2 FOR UPDATE;;
+ERROR HY000: Lock wait timeout exceeded; try restarting transaction
+ROLLBACK;
+id
+2
+ROLLBACK;
+DROP TABLE t1;
+SET GLOBAL innodb_lock_wait_timeout=default;
+SET GLOBAL innodb_deadlock_detect=default;
```

### File: `mysql-test/suite/innodb/t/deadlock_detect.test`

**Changed lines:**
```diff
+#
+# wl#9383 INNODB: ADD AN OPTION TO TURN OFF/ON DEADLOCK CHECKER
+#
+
+--source include/have_innodb.inc
+--source include/not_embedded.inc
+--source include/count_sessions.inc
+
+SET GLOBAL innodb_deadlock_detect=OFF;
+SET GLOBAL innodb_lock_wait_timeout=2;
+
+connect (con1,localhost,root,,);
+
+connection default;
+
+CREATE TABLE t1(
+	id	INT,
+	PRIMARY KEY(id)
+) ENGINE=InnoDB;
+
+INSERT INTO t1 VALUES(1), (2), (3);
+
+BEGIN;
+
+SELECT * FROM t1 WHERE id = 1 FOR UPDATE;
+
+connection con1;
+
+BEGIN;
+
+SELECT * FROM t1 WHERE id = 2 FOR UPDATE;
+
+--send SELECT * FROM t1 WHERE id = 1 FOR UPDATE;
+
+connection default;
+--send SELECT * FROM t1 WHERE id = 2 FOR UPDATE;
+
+connection con1;
+--error ER_LOCK_WAIT_TIMEOUT
+--reap;
+
+ROLLBACK;
+
+connection default;
+--reap;
+
+ROLLBACK;
+
+DROP TABLE t1;
+
... (truncated)
```

### File: `mysql-test/suite/perfschema/r/show_sanity.result`

**Changed lines:**
```diff
+5.6	I_S.SESSION_VARIABLES	INNODB_DEADLOCK_DETECT
+5.6	I_S.SESSION_VARIABLES	INNODB_DEADLOCK_DETECT
```

### File: `mysql-test/suite/sys_vars/r/innodb_deadlock_detect_basic.result`

**Changed lines:**
```diff
+SET @start_global_value = @@global.innodb_deadlock_detect;
+SELECT @start_global_value;
+@start_global_value
+1
+Valid values are 'ON' and 'OFF'
+select @@global.innodb_deadlock_detect in (0, 1);
+@@global.innodb_deadlock_detect in (0, 1)
+1
+select @@global.innodb_deadlock_detect;
+@@global.innodb_deadlock_detect
+1
+select @@session.innodb_deadlock_detect in (0, 1);
+ERROR HY000: Variable 'innodb_deadlock_detect' is a GLOBAL variable
+select @@session.innodb_deadlock_detect;
+ERROR HY000: Variable 'innodb_deadlock_detect' is a GLOBAL variable
+show global variables like 'innodb_deadlock_detect';
+Variable_name	Value
+innodb_deadlock_detect	ON
+show session variables like 'innodb_deadlock_detect';
+Variable_name	Value
+innodb_deadlock_detect	ON
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+VARIABLE_NAME	VARIABLE_VALUE
+innodb_deadlock_detect	ON
+select * from performance_schema.session_variables where variable_name='innodb_deadlock_detect';
+VARIABLE_NAME	VARIABLE_VALUE
+innodb_deadlock_detect	ON
+set global innodb_deadlock_detect='OFF';
+set session innodb_deadlock_detect='OFF';
+ERROR HY000: Variable 'innodb_deadlock_detect' is a GLOBAL variable and should be set with SET GLOBAL
+select @@global.innodb_deadlock_detect;
+@@global.innodb_deadlock_detect
+0
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+VARIABLE_NAME	VARIABLE_VALUE
+innodb_deadlock_detect	OFF
+set @@global.innodb_deadlock_detect=1;
+select @@global.innodb_deadlock_detect;
+@@global.innodb_deadlock_detect
+1
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+VARIABLE_NAME	VARIABLE_VALUE
+innodb_deadlock_detect	ON
+set global innodb_deadlock_detect=0;
+select @@global.innodb_deadlock_detect;
+@@global.innodb_deadlock_detect
+0
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+VARIABLE_NAME	VARIABLE_VALUE
+innodb_deadlock_detect	OFF
... (truncated)
```

### File: `mysql-test/suite/sys_vars/t/innodb_deadlock_detect_basic.test`

**Changed lines:**
```diff
+--source include/have_innodb.inc
+
+SET @start_global_value = @@global.innodb_deadlock_detect;
+SELECT @start_global_value;
+
+#
+# exists as global
+#
+--echo Valid values are 'ON' and 'OFF'
+select @@global.innodb_deadlock_detect in (0, 1);
+select @@global.innodb_deadlock_detect;
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+select @@session.innodb_deadlock_detect in (0, 1);
+--error ER_INCORRECT_GLOBAL_LOCAL_VAR
+select @@session.innodb_deadlock_detect;
+show global variables like 'innodb_deadlock_detect';
+show session variables like 'innodb_deadlock_detect';
+--disable_warnings
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+select * from performance_schema.session_variables where variable_name='innodb_deadlock_detect';
+--enable_warnings
+
+#
+# show that it's writable
+#
+set global innodb_deadlock_detect='OFF';
+--error ER_GLOBAL_VARIABLE
+set session innodb_deadlock_detect='OFF';
+select @@global.innodb_deadlock_detect;
+--disable_warnings
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+--enable_warnings
+set @@global.innodb_deadlock_detect=1;
+select @@global.innodb_deadlock_detect;
+--disable_warnings
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+--enable_warnings
+set global innodb_deadlock_detect=0;
+select @@global.innodb_deadlock_detect;
+--disable_warnings
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+--enable_warnings
+set @@global.innodb_deadlock_detect='ON';
+select @@global.innodb_deadlock_detect;
+--disable_warnings
+select * from performance_schema.global_variables where variable_name='innodb_deadlock_detect';
+--enable_warnings
+
+#
+# incorrect types
... (truncated)
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+static MYSQL_SYSVAR_BOOL(deadlock_detect, innobase_deadlock_detect,
+  PLUGIN_VAR_NOCMDARG,
+  "Enable/disable InnoDB deadlock detector (default ON)."
+  " if set to OFF, deadlock detection is skipped,"
+  " and we rely on innodb_lock_wait_timeout in case of deadlock.",
+  NULL, NULL, TRUE);
+
+  MYSQL_SYSVAR(deadlock_detect),
```

### File: `storage/innobase/include/lock0lock.h`

**Changed lines:**
```diff
+extern my_bool	innobase_deadlock_detect;
+
```

### File: `storage/innobase/lock/lock0lock.cc`

**Changed lines:**
```diff
+/* Flag to enable/disable deadlock detector. */
+my_bool	innobase_deadlock_detect = TRUE;
+
-		const trx_t*	trx);
+		trx_t*		trx);
-	bool	async_rollback = m_trx->in_innodb & TRX_FORCE_ROLLBACK_ASYNC;
-
-	/* This is safe, because DeadlockChecker::check_and_resolve()
-	is invoked when a lock wait is enqueued for the currently
-	running transaction. Because m_trx is a running transaction
-	(it is not currently suspended because of a lock wait),
-	its state can only be changed by this thread, which is
-	currently associated with the transaction. */
-
-	trx_mutex_exit(m_trx);
-
-	/* If transaction is marked for ASYNC rollback then we should
-	not allow it to wait for another lock causing possible deadlock.
-	We return current transaction as deadlock victim here. */
-
-	const trx_t*	victim_trx = async_rollback ? m_trx
-			: DeadlockChecker::check_and_resolve(lock, m_trx);
-
-	trx_mutex_enter(m_trx);
+	const trx_t*	victim_trx =
+			DeadlockChecker::check_and_resolve(lock, m_trx);
-	bool	async_rollback = trx->in_innodb & TRX_FORCE_ROLLBACK_ASYNC;
-	/* Release the mutex to obey the latching order.
-	This is safe, because DeadlockChecker::check_and_resolve()
-	is invoked when a lock wait is enqueued for the currently
-	running transaction. Because trx is a running transaction
-	(it is not currently suspended because of a lock wait),
-	its state can only be changed by this thread, which is
-	currently associated with the transaction. */
-
-	trx_mutex_exit(trx);
-
-	/* If transaction is marked for ASYNC rollback then we should
-	not allow it to wait for another lock causing possible deadlock.
-	We return current transaction as deadlock victim here. */
-
-	const trx_t*	victim_trx = async_rollback ? trx
-			: DeadlockChecker::check_and_resolve(lock, trx);
-
-	trx_mutex_enter(trx);
+	const trx_t*	victim_trx =
+			DeadlockChecker::check_and_resolve(lock, trx);
-@param lock lock the transaction is requesting
-@param trx transaction requesting the lock
+@param[in]	lock lock the transaction is requesting
... (truncated)
```
