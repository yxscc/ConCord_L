# MYSQL-GH-c36989191c02 - MySQL GitHub Commit

## Title
Bug#36388277: pfs-t unit test fails when compiled with -DWITH_LOCK_ORDER=ON

- **SHA**: `c36989191c02adfb07cae9ecf738fa30f70eb21b`
- **Author**: Miroslav Rajcic
- **Date**: 2024-03-12T05:08:33.000+01:00
- **Bug ID**: 36388277
- **Search Query**: lock order

## Commit Message
```
Bug#36388277: pfs-t unit test fails when compiled with -DWITH_LOCK_ORDER=ON

With the source configured using -DWITH_LOCK_ORDER=ON,
some performance schema unit tests are failing:

[runtime_output_directory]$ ./pfs-t | grep "not ok"
not ok 88 - assigned key
not ok 92 - assigned key
not ok 94 - assigned key SX
not ok 300 - index 16
not ok 302 - index 17

The fix was to introduce unit test stub for psi_metric_v1 service
and its initialize/cleanup methods. This prevents additional
rwlocks to be created under unit test when -DWITH_LOCK_ORDER=OFF,
thus making the tests consistent regardless of the configuration.

Change-Id: Idba3426ab79875313a603209b07436791c274b03
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c36989191c02adfb07cae9ecf738fa30f70eb21b
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36388277