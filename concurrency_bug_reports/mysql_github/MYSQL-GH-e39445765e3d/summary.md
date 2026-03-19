# MYSQL-GH-e39445765e3d - MySQL GitHub Commit

## Title
Bug#29901036 SCHEMA SYNCHRONIZATION SHOULD CLEAR THD WARNINGS AND ERRORS AFTER FAILURE

- **SHA**: `e39445765e3d0a1fcbde7d7dda34fce1981bad7b`
- **Author**: Dinesh Surya Prakash
- **Date**: 2019-11-14T18:34:20.000+05:30
- **Bug ID**: 29901036
- **Search Query**: synchronization fix

## Commit Message
```
Bug#29901036 SCHEMA SYNCHRONIZATION SHOULD CLEAR THD WARNINGS AND ERRORS AFTER FAILURE

PROBLEM
=======
Failure handling in schema synchronization involves pushing warnings/errors
to the binlog thread. The schema synchronization is also retried in case of
certain failures which could lead to an accumulation of warnings in the
binlog thread.

FIX
===
Clear warnings and errors after each attempt of schema synchronization.

Change-Id: I3247713d0c97c611111038224ed95b0f7c8a6d92
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e39445765e3d0a1fcbde7d7dda34fce1981bad7b
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29901036