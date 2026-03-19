# MYSQL-GH-d68c59d4bfb5 - MySQL GitHub Commit

## Title
Bug#28412285: UPDATE TSAN.SUPP

- **SHA**: `d68c59d4bfb5ea1a25a21f1f671413341abb3896`
- **Author**: Jon Olav Hauglid
- **Date**: 2018-08-13T13:02:48.000+02:00
- **Bug ID**: 28412285
- **Search Query**: data race

## Commit Message
```
Bug#28412285: UPDATE TSAN.SUPP

Update the Thread Sanitizer suppressions file so that bootstrap + main.1st
runs without warnings.

Also fix a data race for the server_operational_state mysqld.cc
static variable by using std::atomic.

Change-Id: I78a71c274cfb0e3f34b8b7d6eb4c492afaf3efd4
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/d68c59d4bfb5ea1a25a21f1f671413341abb3896
- MySQL Bug: https://bugs.mysql.com/bug.php?id=28412285