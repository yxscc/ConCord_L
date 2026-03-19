# MYSQL-GH-cb8c55d7d243 - MySQL GitHub Commit

## Title
Bug#24510948: ALTER TABLE+INSERT+DROP DB HANG

- **SHA**: `cb8c55d7d243bd26f8b1000b6a75cbf5d83a6b50`
- **Author**: Dyre Tjeldvoll
- **Date**: 2017-09-29T14:12:44.000+02:00
- **Bug ID**: 24510948
- **Search Query**: concurrent access

## Commit Message
```
Bug#24510948: ALTER TABLE+INSERT+DROP DB HANG

Problem: Running insert, alter and drop schema concurrently could
trigger a deadlock.

Root cause was that it was possible to block waiting for a TABLE_SHARE
being opened by another thread while already holding MDL on the
schema. The other thread would, as part of opening the share, attempt
to also acquire MDL on the schema. This could result in a pseudo
deadlock, as the operation would proceed only after the thread
requesting the MDL had timed out.

Solution: When the share is not found in the tdc and there is no prior
MDL on schema, get_table_share() must temporarily release LOCK_open,
acquire MDL on schema, and retry the tdc lookup. This way there is no
need to acquire schema MDL while share->open_in_progress is true. Note
that the MDL now has transaction duration rather than a (shorter) explicit
duration. This should not harm concurrency, as exclusive access to the
schema was always prevented by MDL on a table in it, and concurrent
access is still possible.

(cherry picked from commit 6a87de7a33ba3b9504d9aa6f283701595aa2c1c7)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/cb8c55d7d243bd26f8b1000b6a75cbf5d83a6b50
- MySQL Bug: https://bugs.mysql.com/bug.php?id=24510948