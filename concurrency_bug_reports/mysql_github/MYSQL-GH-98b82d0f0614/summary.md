# MYSQL-GH-98b82d0f0614 - MySQL GitHub Commit

## Title
Bug#32252468 data race on dest_metadata_cache start_pos_

- **SHA**: `98b82d0f0614b22031b03435755f5efa63ee37b0`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:48:42.000+01:00
- **Bug ID**: 32252468
- **Search Query**: data race

## Commit Message
```
Bug#32252468 data race on dest_metadata_cache start_pos_

Problem
=======

ThreadSanitizer reports a data race when running
routertest_component_routing_connection.

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

protect access to start_pos_ data with a mutex.

RB: 25627
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/98b82d0f0614b22031b03435755f5efa63ee37b0
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252468