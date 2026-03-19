# MYSQL-GH-3218379fe953 - MySQL GitHub Commit

## Title
Bug #24961167	CONCURRENT INSERT FAILS IF TABLE DOES REBUILD

- **SHA**: `3218379fe953e304d68fd8147f5dd047883c6707`
- **Author**: Thirunarayanan Balathandayuthapani
- **Date**: 2017-05-18T13:53:27.000+05:30
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #24961167	CONCURRENT INSERT FAILS IF TABLE DOES REBUILD

Analysis:
=========
   During alter table rebuild, InnoDB fails to apply concurrent insert log.
If the insert log record is present across the blocks then apply phase
trying to access the next block without fetching it.

Fix:
====
During virtual column parsing, check whether the record is present
across the blocks before accessing the virtual column information.

Reviewed-by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 16243
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3218379fe953e304d68fd8147f5dd047883c6707