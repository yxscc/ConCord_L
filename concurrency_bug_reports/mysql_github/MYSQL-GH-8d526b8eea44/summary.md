# MYSQL-GH-8d526b8eea44 - MySQL GitHub Commit

## Title
Bug#32252425 data race in wait_timeout_set_

- **SHA**: `8d526b8eea44df04091539432f0e2aab11c3a439`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:46:56.000+01:00
- **Bug ID**: 32252425
- **Search Query**: data race

## Commit Message
```
Bug#32252425 data race in wait_timeout_set_

Problem
=======

ThreadSanitizer reports a data race on mysqlx_wait_timeout_set_

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- make mysqlx_wait_timeout_set_ atomic.

RB: 25624
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8d526b8eea44df04091539432f0e2aab11c3a439
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252425