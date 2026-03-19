# MYSQL-GH-cf2d70ed28b3 - MySQL GitHub Commit

## Title
Bug#36608160 : Race condition in Acl_cache methods

- **SHA**: `cf2d70ed28b35a4ca96632e9b2cc2f5808849f00`
- **Author**: Sai Tharun Ambati
- **Date**: 2024-11-12T17:46:36.000+05:30
- **Bug ID**: 36608160
- **Search Query**: race condition

## Commit Message
```
Bug#36608160 : Race condition in Acl_cache methods

Analysis:
---------
There is a race condition between flushing cache
and obtaining the references to an existing cached
object in the Acl_cache methods.

Fix:
----
We avoid the race condition by:
* Increasing the reference count of the object
  before adding it to the cache.
* Not removing the objects that might be in use
  even if the reference count is zero.
* Adjusting reference count to achieve desired
  removal.

Change-Id: I90f1ba97fea328c91d9377ac8ca835157126546c
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/cf2d70ed28b35a4ca96632e9b2cc2f5808849f00
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36608160