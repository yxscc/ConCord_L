# MYSQL-GH-315fcfdc0ba2 - MySQL GitHub Commit

## Title
BUG#37037967: Race conditions in tests for replication_applier_metrics component

- **SHA**: `315fcfdc0ba27af45121aa9a3e013c5bbdae3d25`
- **Author**: Sven Sandberg
- **Date**: 2024-09-09T11:32:40.000+02:00
- **Bug ID**: N/A
- **Search Query**: atomicity

## Commit Message
```
BUG#37037967: Race conditions in tests for replication_applier_metrics component

* Problem

Generally, tests for the replication_applier_metrics component
introduced in WL#15620 were assuming that, just because one metric had
been updated, metrics that account for the same event were updated
too.  For example, just because the number of committed transactions
has been incremented, it assumed that also the size of committed
transactions has been incremented too. That is generally not true;
each metric is updated by a single atomic counter increment; two such
increments are not atomic together.

* Fix

Introduce new test utility assert_eventually.inc. Use this whenever
needed.

Change-Id: I71cad35496d15898c1ab87487836c1c31b8f2f8d
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/315fcfdc0ba27af45121aa9a3e013c5bbdae3d25