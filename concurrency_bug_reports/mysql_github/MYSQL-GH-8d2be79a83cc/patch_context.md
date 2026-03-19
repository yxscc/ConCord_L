# Patch Context: MYSQL-GH-8d2be79a83cc

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8d2be79a83cc990829535b012229759c06ebcf93

### Commit Message
```
[PATCH] Bug#37548045 Trx_by_id_with_min::insert() during
 get_better_lower_bound_for_already_active_id() can lead to wrong
 s_lower_bound

The fix for
Bug#36729529 can_older_trx_be_still_active shouldn't base decision on trx_sys->rw_trx_list
introduced a subtle bug.
If Trx_by_id_with_min::insert(trx) was called when another thread
executing get_better_lower_bound_for_already_active_id() has
already executed
     auto old_lower_bound = s_lower_bound.load();
     min_seen = s_lower_bound_candidate.load();
but has not yet executed:
     if (s_lower_bound.compare_exchange_weak(old_lower_bound, min_seen)) {
then it could lead to setting the s_lower_bound to a value which is
larger than the trx->id being inserted, if old_lower_bound <= trx->id
and trx->id < min_seen.
The thread doing insert(trx) would call
1. limit_to(s_lower_bound_candidatate, trx_id), but that's too late,
as min_seen was already assigned.
2. limit_to(s_lower_bound, trx_id), but this would be a no-op, in case
the old s_lower_bound was already smaller than trx_id.

The fundamental problem here was that we tried to copy the
s_lower_bound_candidate value to the s_lower_bound "in atomic way",
while other threads might lower the value of s_lower_bound_candidate at
any moment, which we should somehow take into account, yet there is no
simple way to atomically copy from one memory location to another.

This patch solves this problem by not trying to copy from one atomic to
another, instead leaving the value where it is, and simply alternate
between the two atomics, so that each of them can play a role of a
candidate or currently used lower bound. The candidate under
construction is marked by setting its highest bit, so that other threads
do not accidentaly use this value to make decissions. Once we are sure
the candidate value is correct, we simply clear this bit atomically.

Change-Id: I7a777ba4932f5934a1f3659daf378ed7feb98179
---
 storage/innobase/include/trx0sys.h | 248 +++++++++++++++++++++++++----
 storage
```

### File: `storage/innobase/include/trx0sys.h`

**Changed lines:**
```diff
-  /** This value is guaranteed to be always smaller or equal than any id in
-  any of the shards of transactions which finished calling insert(id).
-  I.e. a shard can already contain an id smaller than this value, if
-  insert(id) has still not finished.
-  This is sufficient guarantee, if you only care about "active" transactions
-  in the sense that insert(id) for them has happened before the call.
-  For example, when you want to check if a record you look at could have been
-  modified by any of active transactions, then this is a valid assumption
-  as creating a record happens after insert(id).
-  This value may be way lower than actual minimum, as it is only updated
-  from time to time by get_better_lower_bound_for_already_active_id(). */
-  static std::atomic<trx_id_t> s_lower_bound;
+  /** A "lower bound" is a value which is guaranteed to be smaller or equal than
+  any id in any of the shards of transactions which finished calling insert(id)
+  and have not yet started a call to erase(id).
+  I.e. a shard can already contain an id smaller than this value, if insert(id)
+  has still not finished. This is sufficient guarantee, if you only care about
+  "active" transactions in the sense that insert(id) for them has happened
+  before the call and erase(id) hasn't started. For example, when you want to
+  check if a record you look at could have been modified by any of active
+  transactions, then this is a valid assumption as creating a record happens
+  after insert(id).
+
+  Each of the two values in this array may be used as a lower bound if its
+  highest bit (UPDATING_LOWER_BOUND) is not set. At most one of them has the
+  highest bit set at any given time. If both of them can be used as a lower
+  bound, it follows, that you can use maximum of the two, as the best lower
+  bound estimate. Note that this value may be way lower than actual minimum, as
+  it is only updated from time to time by
+  get_better_lower_bound_for_already_active_id(). The highest bit being set for
+  a given entry means it is currently undergoing the process of updating and its
+  value should not be used until its finished.
+
+  Transactions performing insert(id) should ensure that for each i=0,1:
+  (s_lower_bound[i]&~UPDATING_LOWER_BOUND) <= id
+
+  The property we wish to prove is:
+
+  Claim 1: The value returned by get_cheap_lower_bound_for_already_active_id()
+  is lower or equal to any trx_id for which return from insert(trx->id) has
+  happened-before the call to get_cheap_lower_bound_for_already_active_id()
+  has started and a call to erase(trx->id) (if any at all) will happened-after
+  the return from get_cheap_lower_bound_for_already_active_id().
+
+  Note how weak this property is: it's the burden of the person who wants to
+  use this Claim 1 for anything, to first establish the happens-before relations
+  by other means, and only then the Claim 1 can do any useful work at all. The
+  reason we need only such a weak claim, is because in practice we use
+  get_cheap_lower_bound_for_already_active_id() only when already having in our
+  hands a record which is a proof of activity of some transaction which must
... (truncated)
```

### File: `storage/innobase/trx/trx0sys.cc`

**Changed lines:**
```diff
-std::atomic<trx_id_t> Trx_by_id_with_min::s_lower_bound{0};
-std::atomic<trx_id_t> Trx_by_id_with_min::s_lower_bound_candidate{0};
+std::atomic<trx_id_t> Trx_by_id_with_min::s_lower_bound[2] = {0, 0};
+std::atomic<bool> Trx_by_id_with_min::s_updating_lower_bound{false};
+
-  if (s_lower_bound.load() < min_seen) {
-    trx_id_t not_in_use{0};
+  auto current_lower_bound = get_cheap_lower_bound_for_already_active_id();
+  /* Only do something if it can result in bumping the s_lower_bound. */
+  if (current_lower_bound < min_seen) {
-    if (s_lower_bound_candidate.compare_exchange_strong(not_in_use, min_seen)) {
+    if (!s_updating_lower_bound.exchange(true)) {
+      const size_t index_to_update =
+          s_lower_bound[0].load() < s_lower_bound[1].load() ? 0 : 1;
+      s_lower_bound[index_to_update].store(min_seen | UPDATING_LOWER_BOUND);
+
-      after we have checked it, then T will lower the s_lower_bound_candidate
-      later, which we will handle in the while loop below. */
+      after we have checked it, then T will lower the
+      s_lower_bound[index_to_update] later. For an exhaustive proof see
+      s_lower_bound's doxygen */
-      limit_to(s_lower_bound_candidate, min_seen);
-      /* Since this point s_lower_bound_candidate must a good lower bound of
-      all ids in all shards, except for those which are currently in the
-      middle of insert(trx_id) and have not yet finished a call to
-      limit_to(s_lower_bound_candidate, trx_id).
-      But, such thread T will update s_lower_bound_candidate before updating
-      s_lower_bound. So, in the following dance, either:
-
-      1. we will load() the value T has stored in s_lower_bound_candidate, in
-      which case we will take it into account when storing to s_lower_bound.
-      Good.
-
-      2. we will s_lower_bound_candidate.load() before T stores to it,
-      in which case T will later store to s_lower_bound, which can either:
-
-        2.1. happen before we execute compare_exchange_weak, in which case
-        compare_exchange_weak will fail, and we will retry. Good.
-
-        2.2. happen after we've executed compare_exchange_weak, in which case
-        the thread T will update the s_lower_bound correctly. Good. */
-      while (true) {
-        auto old_lower_bound = s_lower_bound.load();
-        min_seen = s_lower_bound_candidate.load();
-        if (s_lower_bound.compare_exchange_weak(old_lower_bound, min_seen)) {
-          break;
-        }
-      }
-      s_lower_bound_candidate.store(0);
+      limit_to(s_lower_bound[index_to_update], min_seen);
... (truncated)
```
