# MYSQL-GH-bca050b73f4d - MySQL GitHub Commit

## Title
Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

- **SHA**: `bca050b73f4d6ded15ecfb5cdc5a9be7b8ba0219`
- **Author**: Tor Didriksen
- **Date**: 2017-05-31T13:00:50.000+02:00
- **Bug ID**: 26166852
- **Search Query**: data race

## Commit Message
```
Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

Additional patch, fix compile errors and data race in unit test.

sql_base.cc:3152
mdl_ticket may be used uninitialized in this function

several places:
row.st_row_connect_status::thread_id may be used uninitialized in this function

unittest/gunit/test_utils.cc
TSAN reported data race for static variable 'expected_error'

Change-Id: I20ff3d281ae1614858f28dfad107f58ff9268bde
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/bca050b73f4d6ded15ecfb5cdc5a9be7b8ba0219
- MySQL Bug: https://bugs.mysql.com/bug.php?id=26166852