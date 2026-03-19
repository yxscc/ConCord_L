# MYSQL-GH-b4fee85bcd11 - MySQL GitHub Commit

## Title
Bug#31575084 data-race on quarantine_

- **SHA**: `b4fee85bcd1199f6c29c268f13489a34aa9c3b2d`
- **Author**: Jan Kneschke
- **Date**: 2020-07-02T20:29:48.000+02:00
- **Bug ID**: 31575084
- **Search Query**: data race

## Commit Message
```
Bug#31575084 data-race on quarantine_

Problem
=======

The quarantine thread in the round-robin routing strategy checks
if a backend is reachable again.

Adding a backend to quarantine and checking if a backend is
quarantined may happen in different threads and is only partially
protected by a mutex.

When running routertest_component_logging:

- TSAN reports data-race on 'quarantine_'

Change
======

- remove quarantine_manager_mutex as it is unused.
- use quarantine_mutex in all places where quarantine_ is accessed.
- refactored the quarantined data into its own class
- added stdx::monitor

RB: 24736
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/b4fee85bcd1199f6c29c268f13489a34aa9c3b2d
- MySQL Bug: https://bugs.mysql.com/bug.php?id=31575084