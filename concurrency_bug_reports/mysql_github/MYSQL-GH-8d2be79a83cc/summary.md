# MYSQL-GH-8d2be79a83cc - MySQL GitHub Commit

## Title
Bug#37548045 Trx_by_id_with_min::insert() during get_better_lower_bound_for_already_active_id() can 

- **SHA**: `8d2be79a83cc990829535b012229759c06ebcf93`
- **Author**: Jakub Łopuszański
- **Date**: 2025-02-03T12:23:36.000+01:00
- **Bug ID**: 37548045
- **Search Query**: atomicity

## Commit Message
```
Bug#37548045 Trx_by_id_with_min::insert() during get_better_lower_bound_for_already_active_id() can lead to wrong s_lower_bound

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
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8d2be79a83cc990829535b012229759c06ebcf93
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37548045