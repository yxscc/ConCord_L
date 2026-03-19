# Patch Context: MYSQL-GH-2bfc3ea1e24b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2bfc3ea1e24bba98395409f6f9069b256cb5dc02

### Commit Message
```
[PATCH] Bug#37194991: joining 8.4 member into an 8.0 group get stuck
 in recovering state

* Background

Each transaction has two logical timestamps, stored in the GTID event:
sequence_number and last_committed. Before the coordinator schedules
the current transaction, it waits until the transaction whose
sequence_number equals the current transaction's last_committed has
committed. We call this "wait on the dependency". Waiting on a
dependency ensures that conflicting transactions don't execute in
parallel.

The scheme works as long as sequence_number increases by 1 from one
transaction to the next, and each transaction has last_committed <
sequence_number. So, there are three ways that the numbers can be
inconsistent:

I1, last_committed >= sequence_number.
I2. The sequence number is less than or equal to the sequence number
of the preceding transaction.
I3. The sequence_number increases by more than 1 from one transaction
to the next. We call this a "gap in the sequence".

If I1 or I3 occurs, there may be no transaction with sequence_number
equal to the value of last_committed for the current
transaction. Therefore, if the coordinator would wait on the
dependency, it would wait forever. To prevent such deadlocks, the
coordinator checks for all three cases. If it detects I1 or I2, it
reports an error and stops. If it detects I3, it waits for all
previously scheduled transactions to commit (rather than wait on the
dependency). We call such a wait a "barrier".

The source server resets sequence_number to 1 when it rotates the
binlog, so then it expected that case I2 occurs.
Therefore, if the coordinator detects this situation, it
- suppresses the 3 checks,
- and forces a barrier.

It uses two different conditions to determine that the source has
rotated the binlog or we want force a barrier:

C1. there is a format_description_log_event originating from the source;
C2. there is a GTID event having special values for last_committed and sequence_number.

It suppresses 
```

### File: `sql/rpl_mta_submode.cc`

**Changed lines:**
```diff
+  static_assert(SEQ_UNINIT == 0, "MTA scheduling code assumes SEQ_UNINIT is 0");
-    /*
-      Transaction sequence as scheduled may have gaps, even in
-      relay log. In such case a transaction that succeeds a gap will
-      wait for all earlier that were scheduled to finish. It's marked
-      as gap successor now.
-    */
-    static_assert(SEQ_UNINIT == 0, "");
-    if (unlikely(sequence_number > last_sequence_number + 1)) {
-      /*
-        TODO: account autopositioning
-        assert(rli->replicate_same_server_id);
-      */
-      DBUG_PRINT("info", ("sequence_number gap found, "
-                          "last_sequence_number %lld, sequence_number %lld",
-                          last_sequence_number, sequence_number));
-      gap_successor = true;
-    }
+  }
+
+  /*
+    Transaction sequence as scheduled may have gaps, even in
+    relay log. In such case a transaction that succeeds a gap will
+    wait for all earlier that were scheduled to finish. It's marked
+    as gap successor now.
+  */
+  if (unlikely(sequence_number > last_sequence_number + 1)) {
+    DBUG_PRINT("info", ("sequence_number gap found, "
+                        "last_sequence_number %lld, sequence_number %lld",
+                        last_sequence_number, sequence_number));
+    gap_successor = true;
```
