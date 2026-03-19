# Patch Context: MYSQL-GH-371e86f30e5e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/371e86f30e5efae3a732a90d9bf67c03c47634b2

### Commit Message
```
[PATCH] Bug #38310595 when call que_eval_sql, may crash.

Problem:
When modifying the data in the table `que_eval_sql`, it is observed
that the instance occasionally crashes.

Description:
Assume there are two transactions, T1 and T2, modifying the same row
concurrently. T1 has already acquired the lock, while T2 is waiting for
the lock. It is possible that the following situation occurs:

T2 happens to reach the end of que_run_threads_low. Since T1 holds the
lock, T2 is in a lock wait state, and thus the thread's (thr) state is
QUE_THR_LOCK_WAIT, and the transaction's (trx) error_state is
DB_LOCK_WAIT. At this point, T2 has already released the mutex of this
transaction at the end of que_run_threads_low.

Then, T1 starts to commit and finds that there is a transaction (T2)
waiting for the lock. It therefore acquires the lock on T2's
transaction and enters que_thr_end_lock_wait. Inside this function,
since T1's wait_thr is T2's thr, it calls que_thr_move_to_run_state,
which changes the state of T2's thr state from QUE_THR_LOCK_WAIT to
QUE_THR_RUNNING.

Now, T2's thr is in state QUE_THR_RUNNING, but its trx->error_state is
still DB_LOCK_WAIT.

Since T2's lock wait has ended, it attempts to retry
`que_run_threads_low`. However, this breaks the assumption of a clean
error state before starting query execution.

Root cause:
Cleanup of trx->error_state after a lock wait has completed is missing
leading to incorrect trx->error_state in next iteration.

Fix:
After the lock is released, if the `thr->state` is set back to
QUE_THR_RUNNING, but the `trx->error_state` is still DB_LOCK_WAIT,
reset the `trx->error_state` to DB_SUCCESS.

Change-Id: I7de3d2648287e3f1c0d7ece6f1891ce8d3d07715
---
 storage/innobase/que/que0que.cc | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `storage/innobase/que/que0que.cc`

**Changed lines:**
```diff
+  IF_DEBUG(if (thr->graph->sym_tab) { DEBUG_SYNC_C("after_low_with_lock"); });
+      ut_ad(thr_get_trx(thr)->error_state == DB_LOCK_WAIT);
+      thr_get_trx(thr)->error_state = DB_SUCCESS;
```
