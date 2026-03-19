# Patch Context: MYSQL-GH-b0c73fe77c5a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b0c73fe77c5ad9e8fb62f1e3f09db49a6e34ab73

### Commit Message
```
[PATCH] Follow-up patch for bug#13070308.

After the patch that fixes the original bug had been pushed
the xa.test began to fail sporadically with the following
diagnostics:
  query 'reap' failed with wrong errno 1205: 'Lock wait
  timeout exceeded; try restarting transaction', instead of 1213...

It seems that the reason for such sporadically failure is a race condition
in checking for 'Sending data' state in wait_condition loop and acquiring
a real transaction lock during execution of statement 'INSERT SELECT'.
Such race condition arised since there was a time window between the step
when server sets a session state in 'Sending data' value and when the real lock
for transation is acquired. Such race condition could result in successful
execution of the following statement 'DELETE' that else would be failed with
error ER_LOCK_DEADLOCK. As a consequences the XA COMMIT for distributed
tarnsaction doesn't return any info about deadlock condition arised.

To eliminate this race condition we replaced the conditon of waiting for
lock by polling the table information_schema.innodb_trx until transaction will
be locked.
---
 mysql-test/r/xa.result |  3 ++-
 mysql-test/t/xa.test   | 12 ++++++++----
 2 files changed, 10 insertions(+), 5 deletions(-)
```

### File: `mysql-test/r/xa.result`

**Changed lines:**
```diff
-# Waiting until INSERT ... is blocked
+# Waiting for until a transaction with 'INSERT SELECT'
+# will be locked inside innodb subsystem.
```

### File: `mysql-test/t/xa.test`

**Changed lines:**
```diff
+--echo # Waiting for until a transaction with 'INSERT SELECT'
+--echo # will be locked inside innodb subsystem.
+
-  SELECT COUNT(*) = 1 FROM information_schema.processlist
-  WHERE state = "Sending data"
-  AND info = "INSERT INTO t2 SELECT a FROM t1";
+  SELECT COUNT(*) = 1 FROM information_schema.innodb_trx
+  WHERE trx_query = 'INSERT INTO t2 SELECT a FROM t1' AND
+  trx_operation_state = 'starting index read' AND
+  trx_state = 'LOCK WAIT';
+
```
