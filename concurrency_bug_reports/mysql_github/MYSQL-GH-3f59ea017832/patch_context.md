# Patch Context: MYSQL-GH-3f59ea017832

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3f59ea017832ac2028b92bbe191646cd6d4fecc7

### Commit Message
```
[PATCH] Bug#36108639 Reduce lock contention on sendBuffer
 thr_safe_pool::lock

We keep both a thread local as well as global pool of free sendBuffers.
When the sendBuffers can't be allocated from the local pool we go to
the global pool, which require a mutex to be locked.

Likewise we free buffers to the global pool when the local pool has
too many free buffers - also requiring the mutex to be taken.

In order to reduce contention on this global mutex, we attempt to
over-allocate buffers from the global pool when needed, keeping the
excess buffers in the local pool.

However, when releasing excess buffers to the global pool we
just release down to the max_free-limit to be met.

The normal usage pattern of the local buffers is that there are
threads mostly being consumers of the sendBuffers, and other
(send-)threads mostly releasing them. Thus, after having released
to the global pool, such that the max_free-limit is met, we will
most likely soon release more buffers - Once again exceeding the
max_free.

This cause extra contention on the global-pool mutex.

Patch change the amount of buffers being released to the
global pool,  such that once we exceed the max_free-limit, we
reduce the amount of free buffers to 66% of the max_free limit

Change-Id: I35f9d8efdb84f801a1674021d687d29672fd6681
---
 storage/ndb/src/kernel/vm/mt.cpp | 8 ++++++++
 1 file changed, 8 insertions(+)
```

### File: `storage/ndb/src/kernel/vm/mt.cpp`

**Changed lines:**
```diff
+      /**
+       * Reduce contention on global_pool locks:
+       * Releases usually called from a thread doing send. It is likely to soon
+       * send and release more buffers. -> Release to 66% of max_free now, such
+       * that we do not hit max_free immediately in next release.
+       * NOTE: Need to be >= THR_SEND_BUFFER_PRE_ALLOC as well -> it is.
+       */
+      maxfree = (m_max_free * 2) / 3;
```
