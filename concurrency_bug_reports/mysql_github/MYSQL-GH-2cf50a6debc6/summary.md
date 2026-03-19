# MYSQL-GH-2cf50a6debc6 - MySQL GitHub Commit

## Title
Bug#32252442 data race on mock_servers wakeup socket

- **SHA**: `2cf50a6debc6c4697c4fc6c93836b0ca2da55186`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:47:38.000+01:00
- **Bug ID**: 32252442
- **Search Query**: data race

## Commit Message
```
Bug#32252442 data race on mock_servers wakeup socket

Problem
=======

ThreadSanitizer reports a data race on wakeup_sock_send_.send()

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- fix sending a shutdown signal to _all_ worker threads
- wrap wakeup_sock_send_ in a Monitor.

RB: 25625
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/2cf50a6debc6c4697c4fc6c93836b0ca2da55186
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252442