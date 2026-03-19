# MYSQL-GH-7a51040b4306 - MySQL GitHub Commit

## Title
Bug#14018843 - FAULTY LOGICS IN MTS_DEBUG_CONCURRENT_ACCESS HANDLING

- **SHA**: `7a51040b4306b87e92fc3b39ab655e311cb593f6`
- **Author**: Andrei Elkin
- **Date**: 2012-04-30T19:14:26.000+03:00
- **Bug ID**: 14018843
- **Search Query**: concurrent access

## Commit Message
```
Bug#14018843 - FAULTY LOGICS IN MTS_DEBUG_CONCURRENT_ACCESS HANDLING

Introduced to verify MTS concurrent behavior `mts_debug_concurrent_access'
debug flag was unnecessaliry checked by IO thread which leads to a hang like. 

   http://pb2.no.oracle.com/web.py?template=mysql_show_test_failure&search=yes&push_id=3396783&test_id=3400389&test_run=rpl_binlog-debug-big&test_suite=rpl&test_case=rpl_mts_debug

Fixed with excluding other than MTS worker threads 
from checking the debug flag.

One-liner fixes suppressing a warning in rpl_filter_tables_not_exist is piggybacked.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7a51040b4306b87e92fc3b39ab655e311cb593f6
- MySQL Bug: https://bugs.mysql.com/bug.php?id=14018843