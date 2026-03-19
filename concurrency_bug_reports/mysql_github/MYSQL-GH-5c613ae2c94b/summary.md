# MYSQL-GH-5c613ae2c94b - MySQL GitHub Commit

## Title
Bug#32252456 data race on rest_routing

- **SHA**: `5c613ae2c94b67749e6706e562d7effa9539540b`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:48:14.000+01:00
- **Bug ID**: 32252456
- **Search Query**: data race

## Commit Message
```
Bug#32252456 data race on rest_routing

Problem
=======

ThreadSanitizer reports a data race when running
routertest_component_rest_routing.

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- protect access to status data with a mutex.

RB: 25626
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/5c613ae2c94b67749e6706e562d7effa9539540b
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252456