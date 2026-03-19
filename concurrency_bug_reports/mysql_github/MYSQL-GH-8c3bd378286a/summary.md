# MYSQL-GH-8c3bd378286a - MySQL GitHub Commit

## Title
Bug#29719364 - THE BUGFIX FOR BUG#28511326 SEEMS INCORRECT

- **SHA**: `8c3bd378286a7b066e09a155de2f3e192650f574`
- **Author**: Kapil Agrawal
- **Date**: 2020-05-18T11:34:13.000+05:30
- **Bug ID**: 29719364
- **Search Query**: concurrent access

## Commit Message
```
Bug#29719364 - THE BUGFIX FOR BUG#28511326 SEEMS INCORRECT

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

RB#24402
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/8c3bd378286a7b066e09a155de2f3e192650f574
- MySQL Bug: https://bugs.mysql.com/bug.php?id=29719364