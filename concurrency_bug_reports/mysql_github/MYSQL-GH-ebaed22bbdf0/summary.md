# MYSQL-GH-ebaed22bbdf0 - MySQL GitHub Commit

## Title
Bug#30962261 show fields command regression on mysql 8.0

- **SHA**: `ebaed22bbdf0625c43b3116ae52d946c929ba5e1`
- **Author**: Gopal Shankar
- **Date**: 2020-05-13T19:38:13.000+02:00
- **Bug ID**: 30962261
- **Search Query**: concurrent access

## Commit Message
```
Bug#30962261 show fields command regression on mysql 8.0

Problem1: Number of access checks done when executing a INFORMATION_SCHEMA
system view is more than neccessary. This is observed through
performance_schema.profiling table.

Solution: There are access checks done on DD tables that are used by
INFORMATION_SCHEMA system views. As these DD tables are opened under system
view and are not requested explicitly by any SQL statement by user, these
checks become unnessesary. MySQL does perform access check if a SQL
statement explicitly specifies DD table names and does reject such request.
After this patch there are 13 less access checks done, per SHOW FULL FIELDS
command. It is also observed that the patch saves few microsec's for every
SHOW FULL FIELDS command.

Problem2: The bug also reports that the SHOW FULL FIELDS takes more time on
8.0 when compared to 5.7, when mysqlslap tool is run with --concurrency=100.

Analysis: After running few more tests, it is observed that 8.0 performs
better than 5.7 when tested with higher --concurreny values on mysqlslap.
E.g., the 'time' command on mysqlslap show following 'real' user time,

  --concurrency     5.7       8.0
  ===============================
   10             3.02s     4.36s
  100             6.48s     7.79s
  200            15.16s    14.44s
  250         1m:45.19s    19.01s
  300         1m:53.93s    21.90s
  250         2m:02.62s    26.83s

The trend shows that 8.0 continues to performance better on high
concurrency levels. The tests are run on server with several processors.

Change-Id: Ib15bd287b194c0f25fa6e9a63b56479d1a8bade3
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/ebaed22bbdf0625c43b3116ae52d946c929ba5e1
- MySQL Bug: https://bugs.mysql.com/bug.php?id=30962261