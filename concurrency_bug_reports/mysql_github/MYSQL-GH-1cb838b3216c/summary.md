# MYSQL-GH-1cb838b3216c - MySQL GitHub Commit

## Title
Bug#36991949 innodb.bug32554667 is failing on PB2 consistently

- **SHA**: `1cb838b3216c51e2907887b1f769049a577a9030`
- **Author**: Jakub Łopuszański
- **Date**: 2024-12-11T12:46:54.000+01:00
- **Bug ID**: 36991949
- **Search Query**: lock order

## Commit Message
```
Bug#36991949 innodb.bug32554667 is failing on PB2 consistently

This test case was not ensuring any ordering of result set.
This become more prominent now that performance_schema.data_locks
scans the lock system bucket-by-bucket so order depends on hash function
internal details (such as number of buckets which is tied to size of
buffer pool etc.).

Solution:
I have added --sorted_result before the SELECT
Also, I've searched through other test cases to for selects to
performance_schema.data_locks and data_lock_waits, and verified that
they either sort the result set via ORDER BY, or --sorted_result, or
ignore the result, or result must have 1 or 0 rows, etc.

Change-Id: I64734166a96179a8c80bb654c8cc7be6917dcc52
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/1cb838b3216c51e2907887b1f769049a577a9030
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36991949