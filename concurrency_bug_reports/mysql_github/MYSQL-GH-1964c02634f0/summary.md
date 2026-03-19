# MYSQL-GH-1964c02634f0 - MySQL GitHub Commit

## Title
Bug#37465936 data-race in harness::DomainLogger

- **SHA**: `1964c02634f01a91bc33487d7a7093bd66d55160`
- **Author**: Jan Kneschke
- **Date**: 2025-01-10T08:14:56.000+01:00
- **Bug ID**: 37465936
- **Search Query**: data race

## Commit Message
```
Bug#37465936 data-race in harness::DomainLogger

If the DomainLogger is used in multiple threads, the initialization of
the `logger_` leads to a data-race.

init_logger() initializes `logger_` if it isn't initialized yet.

If two threads call init_logger() for the some DomainLogger at the same
time, it leads to a data-race or crash.

Change
======

- serialize the init_logger() with a lock_guard

Change-Id: I729582d711df352744ca6019ee8d69659fe8069e
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/1964c02634f01a91bc33487d7a7093bd66d55160
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37465936