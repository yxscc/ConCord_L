# MYSQL-GH-ae96f9e0658c - MySQL GitHub Commit

## Title
 Bug#38083851 routertest_component_clusterset randomly fails on pb2

- **SHA**: `ae96f9e0658cd29c319ad197808b98359b015554`
- **Author**: Andrzej Religa
- **Date**: 2025-06-17T08:57:48.000+02:00
- **Bug ID**: 38083851
- **Search Query**: race condition

## Commit Message
```
 Bug#38083851 routertest_component_clusterset randomly fails on pb2

 The test changes the state of the cluster in the metadata to "invalid"
 expecting the behaviour that is configured by "invalidated_cluster_policy".
 The problem is that behaviour is instrumented in the same step which creates
 a race condition as the Router can be in the middle of metadata refresh:
 - already read the old invalidated_cluster_policy
 - notices the cluster got invalidated
 - behaves acoording to the old invalidated_cluster_policy, not the one
   that has been set as the test expects

This patch changes the test so that it starts with the desired
invalidated_cluster_policy getting rid of the race condition.

Change-Id: I2c2e34412369cc01b68a9da5daeb5b20a869bac2
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/ae96f9e0658cd29c319ad197808b98359b015554
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38083851