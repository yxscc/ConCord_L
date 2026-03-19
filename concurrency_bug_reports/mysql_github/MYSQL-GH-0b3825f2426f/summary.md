# MYSQL-GH-0b3825f2426f - MySQL GitHub Commit

## Title
Bug#25027185: TSAN: DATA RACE IN MY_TIMER_MICROSECONDS

- **SHA**: `0b3825f2426f7ba019b62eb481fe1a8068fecd18`
- **Author**: Jon Olav Hauglid
- **Date**: 2016-11-08T11:36:16.000+01:00
- **Bug ID**: 25027185
- **Search Query**: data race

## Commit Message
```
Bug#25027185: TSAN: DATA RACE IN MY_TIMER_MICROSECONDS

Fix data race in my_timer_microseconds() - use std::atomic
for static variable modified by multiple threads.

Also add more suppressions needed to run main.alter_table.
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/0b3825f2426f7ba019b62eb481fe1a8068fecd18
- MySQL Bug: https://bugs.mysql.com/bug.php?id=25027185