# MYSQL-GH-534287842405 - MySQL GitHub Commit

## Title
Bug #29719364 THE BUGFIX FOR BUG#28511326 SEEMS INCORRECT

- **SHA**: `534287842405b3b78724c1f06a562a826f204c91`
- **Author**: Kapil Agrawal
- **Date**: 2020-05-19T16:43:31.000+05:30
- **Bug ID**: N/A
- **Search Query**: concurrent access

## Commit Message
```
Bug #29719364 THE BUGFIX FOR BUG#28511326 SEEMS INCORRECT

Problem
-------
The transaction dependency writeset history map doesn't
have protection from concurrent access.

Analysis
--------
This is because we are not locking m_writeset_history by
LOCK_slave_trans_dep_tracker at all places wherever it is
accessed whereas the same object is getting locked while
clearing the history map.

Fix
---
The Writeset_history::m_writeset_history is now guarded by
LOCK_slave_trans_dep_tracker where ever it is accessed and
this protects concurrent update on Writeset_history::
m_writeset_history.

Note : This bug fix also protects m_opt_tracking_mode variable
       explicitly using atomics.

RB#24250
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/534287842405b3b78724c1f06a562a826f204c91