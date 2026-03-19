# MYSQL-GH-10b3aaa5e883 - MySQL GitHub Commit

## Title
Merge branch mysql-8.4 into mysql-trunk

- **SHA**: `10b3aaa5e883ed8d6bea23a1d703800f42cfd851`
- **Author**: Jakub Łopuszański
- **Date**: 2024-09-05T19:26:38.000+02:00
- **Bug ID**: 36302624
- **Search Query**: lock order

## Commit Message
```
Merge branch mysql-8.4 into mysql-trunk

This merges the mysql-8.4 back to mysql-trunk, after
Bug#36302624 performance_schema.data_lock_waits is generated with O(N^3) complexity
was backported from mysql-trunk to mysql-8.0 and then merged to
mysql-8.4.
This is not a "null-merge", because during the backport effort we've
identified some issues and thus this merge brings following fixes:
* remove unused mysql-test/suite/perfschema/t/many_data_locks-master.opt
* fixes to Bitset<>::find_set and its usages on 32-bit platforms where
  size_t and uint64_t are not the same type
* alphabetic order in CMakeList.txt
* missing include for div_ceil

Change-Id: Ia25fb7b3d7c8f526245363400685400c144d593e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/10b3aaa5e883ed8d6bea23a1d703800f42cfd851
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36302624