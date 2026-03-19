# MYSQL-GH-a8cce4d0a3c6 - MySQL GitHub Commit

## Title
Bug #36163502  Performance schema counter increments make

- **SHA**: `a8cce4d0a3c624de74e4baa2e7cb39fa84afeb0f`
- **Author**: Mohammad Tafzeel Shams
- **Date**: 2024-09-05T06:21:28.000+02:00
- **Bug ID**: N/A
- **Search Query**: mutex

## Commit Message
```
Bug #36163502  Performance schema counter increments make
               parallel index create slow

Symptom:
Adding indexes using Parallel Index Builder are much slower
when PFS is turned on (which it is by default).

Root cause:
- A single call to Alter_stage::inc() is causing a huge
  performance impact.
- There are race conditions in Alter_stage class.

Fix:
- Caches the amount of rows fetched and reports it periodically,
  based on number of records per page.
- Add mutex to the Alter_stage class.

Change-Id: Id72b63067377f77741c2e96994495c27708dd162
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a8cce4d0a3c624de74e4baa2e7cb39fa84afeb0f