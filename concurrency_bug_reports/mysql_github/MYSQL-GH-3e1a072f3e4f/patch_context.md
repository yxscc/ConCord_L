# Patch Context: MYSQL-GH-3e1a072f3e4f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3e1a072f3e4f130d6db5a1e07c603fbca7337b0e

### Commit Message
```
[PATCH] Bug#35327006: Stabilize the weekly runs [noclose]

Some replication tests fail when running mtr with --hypergraph.

These tests check how replication behaves in certain situations when
statements have to wait for locks, and they are therefore sensitive to
changes in query plans. A change in the query plan may affect which
looks are acquired, and in which order they are acquired, and change
which statements time out or get into a deadlock.

In these tests, a DELETE statement is expected to perform an index
range scan. However, the hypergraph optimizer chooses a table scan
instead. It is a reasonable choice, since the table is very small and
it doesn't really matter which access method is chosen from a cost
perspective. But it changes the order in which the rows are seen and
locked, which is enough to make the test fail.

Fixed by adding an index hint to make the statements use the desired
access method, regardless of which optimizer is used.

Change-Id: Ib95500c344fc0285690631b90b66935a12ec6d1e
---
 ...mts_replica_preserve_commit_order_deadlock.result |  8 ++++----
 ...plica_preserve_commit_order_deadlock_error.result |  2 +-
 ...mts_spco_deadlock_slave_trans_retries_hang.result |  4 ++--
 ...l_mts_replica_preserve_commit_order_deadlock.test |  8 ++++----
 ...replica_preserve_commit_order_deadlock_error.test |  2 +-
 ...l_mts_spco_deadlock_slave_trans_retries_hang.test | 12 ++++++------
 6 files changed, 18 insertions(+), 18 deletions(-)
```

### File: `mysql-test/suite/rpl/r/rpl_mts_replica_preserve_commit_order_deadlock.result`

**Changed lines:**
```diff
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
```

### File: `mysql-test/suite/rpl/r/rpl_mts_replica_preserve_commit_order_deadlock_error.result`

**Changed lines:**
```diff
-DELETE FROM t1 WHERE c2 <= 1;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 1;
```

### File: `mysql-test/suite/rpl/r/rpl_mts_spco_deadlock_slave_trans_retries_hang.result`

**Changed lines:**
```diff
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
```

### File: `mysql-test/suite/rpl/t/rpl_mts_replica_preserve_commit_order_deadlock.test`

**Changed lines:**
```diff
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
```

### File: `mysql-test/suite/rpl/t/rpl_mts_replica_preserve_commit_order_deadlock_error.test`

**Changed lines:**
```diff
-DELETE FROM t1 WHERE c2 <= 1;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 1;
```

### File: `mysql-test/suite/rpl/t/rpl_mts_spco_deadlock_slave_trans_retries_hang.test`

**Changed lines:**
```diff
-INSERT INTO t1 VALUES(11, NULL); # Transaction 1
-DELETE FROM t1 WHERE c2 <= 3;    # Transaction 2
-INSERT INTO t1 VALUES(21, 21);   # Transaction 3
-INSERT INTO t1 VALUES(22, 22);   # Transaction 4
-INSERT INTO t1 VALUES(23, 23);   # Transaction 5
+INSERT INTO t1 VALUES(11, NULL);                  # Transaction 1
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3; # Transaction 2
+INSERT INTO t1 VALUES(21, 21);                    # Transaction 3
+INSERT INTO t1 VALUES(22, 22);                    # Transaction 4
+INSERT INTO t1 VALUES(23, 23);                    # Transaction 5
-DELETE FROM t1 WHERE c2 <= 3;
+DELETE /*+ INDEX(t1 c2) */ FROM t1 WHERE c2 <= 3;
```
