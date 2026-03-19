# MYSQL-GH-c57570342eb9 - MySQL GitHub Commit

## Title
Bug #18883885 INNODB: LATCHING ORDER VIOLATION WHILE INSERTING TO BLOB DATA

- **SHA**: `c57570342eb9680665047b3325540faa54bd4ec6`
- **Author**: Annamalai Gurusami
- **Date**: 2014-08-19T06:21:01.000+02:00
- **Bug ID**: N/A
- **Search Query**: lock order

## Commit Message
```
Bug #18883885 INNODB: LATCHING ORDER VIOLATION WHILE INSERTING TO BLOB DATA

Problem:

In the latch order checking code, the following assert failed in SyncDebug::lock():

                        ut_a(latches->empty()
                             || latch->m_level == SYNC_LEVEL_VARYING
                             || latch->m_level == SYNC_NO_ORDER_CHECK
                             || latches->back()->m_level == SYNC_NO_ORDER_CHECK
                             || latches->back()->m_level == SYNC_LEVEL_VARYING
                             || latches->back()->m_level >= latch->m_level);


Solution:

There were three issues that we identified:

1.  For intrinsic tables, there is no need to take index->lock.  We now avoid
    taking index->lock for intrinsic tables.
2.  When a SX lock is recursively taken, sync_check_relock() must be called
    instead of sync_check_lock().
3.  If we take an index lock (SYNC_INDEX_TREE), and then the space
    latch (SYNC_FSP) and we recursively take index lock (SYNC_INDEX_TREE), then
    this is not violating the latch order.


rb#6364 approved by Sunny
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c57570342eb9680665047b3325540faa54bd4ec6