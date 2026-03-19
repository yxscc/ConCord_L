# MYSQL-GH-de009cb0030b - MySQL GitHub Commit

## Title
Bug#31024814 data race in signal handler thread

- **SHA**: `de009cb0030bbda07161b820bb85ec38a5309531`
- **Author**: Jan Kneschke
- **Date**: 2020-03-11T16:09:19.000+01:00
- **Bug ID**: 31024814
- **Search Query**: data race

## Commit Message
```
Bug#31024814 data race in signal handler thread

Problem
-------

There is data-race around 'log_reopen_cond' which is

1. read by the signal-handler thread
2. destroyed when the main executable terminates

As the signal-handler thread is detached, it finishes
independently from the main exectuables and may read a
destroy object.

reported by thread-sanitizer (tsan).

Change
------

- make the signal-handler thread owned by the Loader
- terminate and join the signal-handler thread when Loader terminated
- block signals earlier in the Loader lifecycle

RB: 24065
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/de009cb0030bbda07161b820bb85ec38a5309531
- MySQL Bug: https://bugs.mysql.com/bug.php?id=31024814