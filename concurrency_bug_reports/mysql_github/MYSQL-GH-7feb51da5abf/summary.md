# MYSQL-GH-7feb51da5abf - MySQL GitHub Commit

## Title
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload

- **SHA**: `7feb51da5abfc449eae851095d349c40b671fd05`
- **Author**: Alexey Botchkov
- **Date**: 2010-03-09T14:19:10.000+04:00
- **Bug ID**: 51377
- **Search Query**: concurrent access

## Commit Message
```
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload
    the fill_schema_processlist function accesses THD::query() without proper protection
    so the parallel thread killing can lead to access to the freed meemory.

per-file comments:
  sql/sql_load.cc
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload
    the THD::set_query_inner() call needs to be protected.
    But here we don't need to change the original thd->query() at all.
  sql/sql_show.cc
Bug#51377      Crash in information_schema / processlist on concurrent DDL workload
    protect the THD::query() access with the THD::LOCK_thd_data mutex.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7feb51da5abfc449eae851095d349c40b671fd05
- MySQL Bug: https://bugs.mysql.com/bug.php?id=51377