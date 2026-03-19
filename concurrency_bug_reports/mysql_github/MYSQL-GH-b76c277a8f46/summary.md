# MYSQL-GH-b76c277a8f46 - MySQL GitHub Commit

## Title
BUG#12574820: binlog.binlog_tmp_table timing out in daily and weekly trunk run

- **SHA**: `b76c277a8f46f7e1047099df4686cb06c26a08fa`
- **Author**: Sven Sandberg
- **Date**: 2011-05-26T12:50:43.000+02:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
BUG#12574820: binlog.binlog_tmp_table timing out in daily and weekly trunk run
Problem: MYSQL_BIN_LOG::reset_logs acquires mutexes in wrong order.
The correct order is first LOCK_thread_count and then LOCK_log. This function
does it the other way around. This leads to deadlock when run in parallel
with a thread that takes the two locks in correct order. For example, a thread
that disconnects will take the locks in the correct order.
Fix: change order of the locks in MYSQL_BIN_LOG::reset_logs:
first LOCK_thread_count and then LOCK_log.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b76c277a8f46f7e1047099df4686cb06c26a08fa