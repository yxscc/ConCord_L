# MYSQL-GH-d03adb871b30 - MySQL GitHub Commit

## Title
Bug#28510721 TSAN: DATA RACE IN EVENT_QUEUE::LOCK_DATA

- **SHA**: `d03adb871b309cf0431316f14d16bcfe305a9a8c`
- **Author**: Jon Olav Hauglid
- **Date**: 2018-08-16T12:59:15.000+02:00
- **Bug ID**: 28510721
- **Search Query**: data race

## Commit Message
```
Bug#28510721 TSAN: DATA RACE IN EVENT_QUEUE::LOCK_DATA

Fix data race in Event_queue::Lock_data() by making
Event_queue::mutex_last_attempted_lock_at_line
             mutex_last_attempted_lock_in_func
             mutex_queue_data_attempting_lock
atomic variables.

The contents of these variables are printed by the SIGHUP
signal handler and by COM_DEBUG if the events scheduler is
active. Note that since these variables are updated separately,
it is still not guaranteed that they together form a consistent
state.

Change-Id: Ie7719ab78eceb3a6afb0cdd2e959aaccc4a7c1b3
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/d03adb871b309cf0431316f14d16bcfe305a9a8c
- MySQL Bug: https://bugs.mysql.com/bug.php?id=28510721