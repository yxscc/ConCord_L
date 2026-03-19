# MYSQL-GH-28221b943032 - MySQL GitHub Commit

## Title
Bug#32252406 data race in rest_metadata_cache

- **SHA**: `28221b9430328295ee9d8b8e23680884baf56ce7`
- **Author**: Jan Kneschke
- **Date**: 2020-12-09T11:46:26.000+01:00
- **Bug ID**: 32252406
- **Search Query**: data race

## Commit Message
```
Bug#32252406 data race in rest_metadata_cache

Problem
=======

ThreadSanitizer reports a data race on last_refresh_succeeded when
running the routertest_component_rest_metadata_cache.

Change
======

- protect access to the status information that's exposed to the
  rest_metadata_cache plugin with a Monitor

RB: 25623
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/28221b9430328295ee9d8b8e23680884baf56ce7
- MySQL Bug: https://bugs.mysql.com/bug.php?id=32252406