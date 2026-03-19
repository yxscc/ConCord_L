# Patch Context: MYSQL-GH-21de4551e904

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/21de4551e90435d3fa1b36ad0a043c78ce1ea51c

### Commit Message
```
[PATCH] BUG#36729529 can_older_trx_be_still_active shouldn't base
 decision on trx_sys->rw_trx_list

The can_older_trx_be_still_active(max_trx_id) used two different
algorithms of checking if max_trx_id is larger or equal to any of active
transaction ids.

If the trx_sys->mutex was not congested it acquired it without waiting
and compared the max_trx_id to the minimum id in trx_sys->rw_trx_list.

This was wrong, because transactions are removed from this list *before*
they are officially releasing implicit locks - that happens later,
without trx_sys->mutex protection, when the trx is removed from
trx_sys->shards[].active_rw_trxs.

If the trx_sys->mutex was congested it fallen back to algorithm which
was correct, and didn't require this mutex: iterating over
trx_sys->shards[i].active_rw_trxs.peek().min_id() comparing it to
max_trx_id.

Side note: This was correct even though all store()s to the atomics
involved were memory_order_release, because it was assumed that the
max_trx_id comes from reading a page which had to happen after writing
to that page, which is sequenced after a transaction finishes
insert(id), thus the load() would see this value (or fresher), thanks
to ordering caused by page's latch x_unlock from thread that modified
the page happening-before all subsequent page reads that acquire this
latch (and in case of eviction: preads() happening-after pwrites()).

Unfortunately simply removing the first algorithm and only using the
second one was not very good for performance on idle server - iterating
over 256 shards takes more time, then acquiring uncongested mutex to
check one value. (10x slower in my testing).

Thus this patch, not only removes the first algorithm but also optimizes
the second, by maintaining atomic<trx_id> s_lower_bound value smaller
than all the id in the trx_sys->shards[].active_rw_trxs (if we only
consider those for which insert(id) happened before).
Note that this is very tricky. The simple part is to make it lower each
time we ins
```

### File: `storage/innobase/include/trx0sys.h`

**Changed lines:**
```diff
-  std::atomic<trx_id_t> m_min_id{0};
+  std::atomic<trx_id_t> m_min_id{TRX_ID_MAX};
+
+  /** This value is guaranteed to be always smaller or equal than any id in
+  any of the shards of transactions which finished calling insert(id).
+  I.e. a shard can already contain an id smaller than this value, if
+  insert(id) has still not finished.
+  This is sufficient guarantee, if you only care about "active" transactions
+  in the sense that insert(id) for them has happened before the call.
+  For example, when you want to check if a record you look at could have been
+  modified by any of active transactions, then this is a valid assumption
+  as creating a record happens after insert(id).
+  This value may be way lower than actual minimum, as it is only updated
+  from time to time by get_better_lower_bound_for_already_active_id(). */
+  static std::atomic<trx_id_t> s_lower_bound;
+
+  /** This is used during get_better_lower_bound_for_already_active_id() to
+  announce that it is trying to establish new value for s_lower_bound, and
+  this is the current candidate. This value is 0 if no such process is under
+  way, and changed to non-zero by the only thread chosen to perform it, thus
+  it also serves the purpose of "mutex". Transactions executing insert(id)
+  should limit this atomic to id, to help the process. */
+  static std::atomic<trx_id_t> s_lower_bound_candidate;
+
+  /** Performs an equivalent of if(upper_bound<v)v=upper_bound atomically.
+  @param[in] a           The atomic we want to limit to upper_bound
+  @param[in] upper_bound The upper_bound we want to impose on a */
+  static void limit_to(std::atomic<trx_id_t> &a, trx_id_t upper_bound) {
+    trx_id_t v = a.load();
+    while (upper_bound < v) {
+      a.compare_exchange_weak(v, upper_bound);
+    }
+  }
+  /** Returns a value which is lower or equal to id of any transaction
+  for which insert(id) happened before the call started, and erase(id)
+  has not happened before the start of the call. @see s_lower_bound
+  Note that this value never increases unless someone calls
+  @see get_better_lower_bound_for_already_active_id() */
+  static trx_id_t get_cheap_lower_bound_for_already_active_id() {
+    return s_lower_bound.load();
+  }
+  /** @see get_cheap_lower_bound_for_already_active_id() from which this
+  function differs by executing a tighter estimation. If it is indeed
+  better, then as a side effect it will bump the value of s_lower_bound
+  used by get_cheap_lower_bound_for_already_active_id()*/
+  static trx_id_t get_better_lower_bound_for_already_active_id();
+
-    if (m_by_id.size() == 1 ||
-        trx_id < m_min_id.load(std::memory_order_relaxed)) {
-      m_min_id.store(trx_id, std::memory_order_release);
... (truncated)
```

### File: `storage/innobase/lock/lock0lock.cc`

**Changed lines:**
```diff
-  if (mutex_enter_nowait(&trx_sys->mutex) != 0) {
-    ut_ad(!trx_sys_mutex_own());
-    /* The mutex is currently locked by somebody else. Instead of wasting time
-    on spinning and waiting to acquire it, we loop over the shards and check if
-    any of them contains a value in the range (-infinity,max_old_active_id].
-    NOTE: Do not be tempted to "cache" the minimum, until you also enforce that
-    transactions are inserted to shards in a monotone order!
-    Current implementation heavily depends on the property that even if we put
-    a trx with smaller id to any structure later, it could not have modified a
-    row the caller saw earlier. */
-    static_assert(TRX_SHARDS_N < 1000, "The loop should be short");
-    for (auto &shard : trx_sys->shards) {
-      if (shard.active_rw_trxs.peek().min_id() <= max_old_active_id) {
-        return true;
-      }
-    }
-    return false;
-  }
-  ut_ad(trx_sys_mutex_own());
-  const trx_t *trx = UT_LIST_GET_LAST(trx_sys->rw_trx_list);
-  if (trx == nullptr) {
-    trx_sys_mutex_exit();
-    return false;
-  }
-  assert_trx_in_rw_list(trx);
-  const trx_id_t min_active_now_id = trx->id;
-  trx_sys_mutex_exit();
-  return min_active_now_id <= max_old_active_id;
+  /* We call get_better_lower_bound_for_already_active_id() only if the
+  secondary index page is one of those (hopefully few) which were modified
+  "recently" w.r.t. get_cheap_lower_bound_for_already_active_id(). This update
+  is made here, as opposed to Trx_by_id_with_min::erase(id), because the later
+  is called for each commit and in a typical workload, where transactions commit
+  roughly in FIFO order, the erased id would indeed be minimal most of the time,
+  so we'd probably try to update the lower bound on almost each commit, even
+  though a better upper bound is needed only when the old one is not good
+  enough, which we check here. */
+  return Trx_by_id_with_min::get_cheap_lower_bound_for_already_active_id() <=
+             max_old_active_id &&
+         Trx_by_id_with_min::get_better_lower_bound_for_already_active_id() <=
+             max_old_active_id;
```

### File: `storage/innobase/trx/trx0sys.cc`

**Changed lines:**
```diff
+#include <atomic>
+std::atomic<trx_id_t> Trx_by_id_with_min::s_lower_bound{0};
+std::atomic<trx_id_t> Trx_by_id_with_min::s_lower_bound_candidate{0};
+trx_id_t Trx_by_id_with_min::get_better_lower_bound_for_already_active_id() {
+  trx_id_t min_seen = TRX_ID_MAX;
+  static_assert(TRX_SHARDS_N < 1000, "The loop should be short");
+  /* This read of all shards is not that costly in comparison to alternatives
+  like having higher probability of diving into PK or hammering
+  s_lower_bound_candidate with CAS from multiple threads trying to "help". */
+  for (size_t i = 0; i < TRX_SHARDS_N; ++i) {
+    min_seen =
+        std::min(min_seen, trx_sys->shards[i].active_rw_trxs.peek().min_id());
+  }
+
+  if (s_lower_bound.load() < min_seen) {
+    trx_id_t not_in_use{0};
+    /* Get the exclusive right to update the s_lower_bound and get help of other
+    threads in updating the s_lower_bound_candidate. */
+    if (s_lower_bound_candidate.compare_exchange_strong(not_in_use, min_seen)) {
+      /* Check all the slots again. If another thread T lowers a value in a slot
+      after we have checked it, then T will lower the s_lower_bound_candidate
+      later, which we will handle in the while loop below. */
+      for (size_t i = 0; i < TRX_SHARDS_N; ++i) {
+        min_seen = std::min(min_seen,
+                            trx_sys->shards[i].active_rw_trxs.peek().min_id());
+      }
+      limit_to(s_lower_bound_candidate, min_seen);
+      /* Since this point s_lower_bound_candidate must a good lower bound of
+      all ids in all shards, except for those which are currently in the
+      middle of insert(trx_id) and have not yet finished a call to
+      limit_to(s_lower_bound_candidate, trx_id).
+      But, such thread T will update s_lower_bound_candidate before updating
+      s_lower_bound. So, in the following dance, either:
+
+      1. we will load() the value T has stored in s_lower_bound_candidate, in
+      which case we will take it into account when storing to s_lower_bound.
+      Good.
+
+      2. we will s_lower_bound_candidate.load() before T stores to it,
+      in which case T will later store to s_lower_bound, which can either:
+
+        2.1. happen before we execute compare_exchange_weak, in which case
+        compare_exchange_weak will fail, and we will retry. Good.
+
+        2.2. happen after we've executed compare_exchange_weak, in which case
+        the thread T will update the s_lower_bound correctly. Good. */
+      while (true) {
+        auto old_lower_bound = s_lower_bound.load();
+        min_seen = s_lower_bound_candidate.load();
+        if (s_lower_bound.compare_exchange_weak(old_lower_bound, min_seen)) {
... (truncated)
```

### File: `storage/innobase/trx/trx0trx.cc`

**Changed lines:**
```diff
-          ut_ad(trx_get_shard_no(trx_by_id_with_min.min_id()) == trx_shard_no);
+#ifdef UNIV_DEBUG
+          /* This invariant will be needed by future calls to erase() as its
+          body assumes the new minimum can be found by adding k*TRX_SHARDS_N. */
+          const auto new_min_id = trx_by_id_with_min.min_id();
+          ut_ad(new_min_id == TRX_ID_MAX ||
+                trx_get_shard_no(new_min_id) == trx_shard_no);
+#endif
```
