# MYSQL-GH-338db8e5a364 - MySQL GitHub Commit

## Title
Bug#38375376 Unit test pfs-t fails due to incorrect number of tests expected

- **SHA**: `338db8e5a3643166ff81198f152f3b6faef89d58`
- **Author**: Marc Alff
- **Date**: 2025-09-01T11:03:37.000+02:00
- **Bug ID**: 38375376
- **Search Query**: mutex

## Commit Message
```
Bug#38375376 Unit test pfs-t fails due to incorrect number of tests expected

Problem

Unit test pfs-t fails, executing only 428 tests out of 430 expected.

Root cause

The following commit:

  commit 956c01f8bf59ec39bd18b22229c4de7891b30b5b
  Author: Nuno Carvalho <nuno.carvalho@oracle.com>
  Date:   Tue Aug 26 15:23:24 2025 +0200

      WL#13955: Remove replica_parallel_type

      This worklog removes the system variable replica_parallel_type and
      its associated functionality.
      The replication applier will rely on the logical clock
      parallelization algorithm that covers all user scenarios.

      Change-Id: I733f6bd821427a37fc3bbe10f88bc961a0752300

changed file storage/perfschema/terminology_use_previous.cc,
and removed entries in the terminology maps, in:
- mutex_map_8_0_26
- cond_map_8_0_26

This changed the number of tests performed by pfs-t.cc,
in test_terminology_use_previous()

Fix

Adjust the number of expected tests in pfs-t.cc

Change-Id: Id14e7171ab5d2599c5904d2aa8ee3c9e05a41dfb
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/338db8e5a3643166ff81198f152f3b6faef89d58
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38375376