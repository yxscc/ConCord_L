# MYSQL-GH-eb6c9064e7e4 - MySQL GitHub Commit

## Title
Bug#36568964 Test concurrent_grants fails

- **SHA**: `eb6c9064e7e4137f24c79d06e3cae86b0e843cb1`
- **Author**: John David Duncan
- **Date**: 2024-04-30T10:23:28.000-07:00
- **Bug ID**: 36568964
- **Search Query**: mutex

## Commit Message
```
Bug#36568964 Test concurrent_grants fails

The destructor for NDB_SCHEMA_OBJECT makes several assertions about
the state of the schema object. However, the state is protected by
a mutex, and the destructor does not acquire this mutex before testing
the state. This could explain the rare intermittent failure seen in
this bug report.

Acquire the mutex in the destructor.

Change-Id: I4b8568f491244854b2295535308d680cd931a98c
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/eb6c9064e7e4137f24c79d06e3cae86b0e843cb1
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36568964