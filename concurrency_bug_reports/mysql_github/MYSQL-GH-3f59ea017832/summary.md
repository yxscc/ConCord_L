# MYSQL-GH-3f59ea017832 - MySQL GitHub Commit

## Title
Bug#36108639 Reduce lock contention on sendBuffer thr_safe_pool::lock

- **SHA**: `3f59ea017832ac2028b92bbe191646cd6d4fecc7`
- **Author**: Ole John Aske
- **Date**: 2023-12-14T14:00:35.000+01:00
- **Bug ID**: 36108639
- **Search Query**: mutex

## Commit Message
```
Bug#36108639 Reduce lock contention on sendBuffer thr_safe_pool::lock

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
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3f59ea017832ac2028b92bbe191646cd6d4fecc7
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36108639