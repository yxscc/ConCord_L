# MYSQL-GH-ce499f3299cd - MySQL GitHub Commit

## Title
Bug#35221441: FLUSH TABLE FOR EXPORT can lead to deadlock

- **SHA**: `ce499f3299cd891f106cf08a5889040eb5c03117`
- **Author**: Krystian Warzocha
- **Date**: 2025-10-08T16:50:29.000+02:00
- **Bug ID**: 35221441
- **Search Query**: deadlock

## Commit Message
```
Bug#35221441: FLUSH TABLE FOR EXPORT can lead to deadlock

Analysis:
---------
The clone GTID thread is using atomics to manage the state of GTID
storage process. It uses gtid_executed table to store GTID sets. When
using this table it accesses table cache (table_cache_manager).
The drop table process locks all table caches in tdc_remove_table and
before removing the table it needs to close it. To do it looks it up in
dict_sys->table_LRU or dict_sys->table_non_LRU (if only for validation).
To do that it acquires dict_sys->mutex. The flush table process calls
row_quiesce_set_state which locks dict_sys->mutex as well and all
indexes of the table and waits for GTID clone process to complete
saving GTID set before chaning purge process state to running.

Problem:
--------
When gtid mode is on and there are concurrent DROP TABLE and
FLUSH TABLE then there is a possibility of deadlock between clone gtid
thread and 2 threads responsible for dropping table and flushing:
1. Clone gtid thread saving gtid and waiting for table cache lock in
Gtid_table_persistor::save.
2. Flush table thread acquired dict_sys mutex and is waiting for clone
gtid save to complete in row_quiesce_set_state.
3. Drop table thread acquired table cache lock in tdc_remove_table and
waits for dict_sys mutex in dict_table_close.

Fix:
----
Flush table thread in row_quiesce_set_state no longer waits for cloning
of GTIDs to complete.

Change-Id: Iad7d13763bff9edd93335c30c46d3995df600b91
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/ce499f3299cd891f106cf08a5889040eb5c03117
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35221441