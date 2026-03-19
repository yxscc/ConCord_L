# MYSQL-GH-3e1a072f3e4f - MySQL GitHub Commit

## Title
Bug#35327006: Stabilize the weekly runs [noclose]

- **SHA**: `3e1a072f3e4f130d6db5a1e07c603fbca7337b0e`
- **Author**: Knut Anders Hatlen
- **Date**: 2024-06-28T10:07:21.000+02:00
- **Bug ID**: 35327006
- **Search Query**: deadlock

## Commit Message
```
Bug#35327006: Stabilize the weekly runs [noclose]

Some replication tests fail when running mtr with --hypergraph.

These tests check how replication behaves in certain situations when
statements have to wait for locks, and they are therefore sensitive to
changes in query plans. A change in the query plan may affect which
looks are acquired, and in which order they are acquired, and change
which statements time out or get into a deadlock.

In these tests, a DELETE statement is expected to perform an index
range scan. However, the hypergraph optimizer chooses a table scan
instead. It is a reasonable choice, since the table is very small and
it doesn't really matter which access method is chosen from a cost
perspective. But it changes the order in which the rows are seen and
locked, which is enough to make the test fail.

Fixed by adding an index hint to make the statements use the desired
access method, regardless of which optimizer is used.

Change-Id: Ib95500c344fc0285690631b90b66935a12ec6d1e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3e1a072f3e4f130d6db5a1e07c603fbca7337b0e
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35327006