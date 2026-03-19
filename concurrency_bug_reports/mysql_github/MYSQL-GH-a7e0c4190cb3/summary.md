# MYSQL-GH-a7e0c4190cb3 - MySQL GitHub Commit

## Title
Bug#34929814  Inconsistent FTS state in concurrent scenarios

- **SHA**: `a7e0c4190cb39f0b3bab6dea1cdc6ad56fb9bd88`
- **Author**: Andrzej Jarzabek
- **Date**: 2024-03-07T05:14:14.000+01:00
- **Bug ID**: 34929814
- **Search Query**: concurrent access

## Commit Message
```
Bug#34929814  Inconsistent FTS state in concurrent scenarios
Bug#36347647  Contribution by Tencent: Resiliency issue in fts_sync_commit

Symptoms:
During various operations on tables containing FTS indexes
the state of FTS as comitted to database may become
inconsistent, affecting the following scenarios:
 - the server terminates when synchronizing the FTS cache,
 - synchronization of FTS cache occurs concurrently with
   another FTS operation
This inconsistency may lead to various negative effects
including incorrect query results.
An example operation which forces the synchronization of
FTS cach is OPTIMIZE TABLE with
innodb_optimize_fulltext_only set to ON.

Root Cause:
Function 'fts_cmp_set_sync_doc_id' and 'fts_sql_commit' use
different  trx_t objects in function 'fts_sync_commit'.
This causes a scenario where 'synced_doc_id' in the config
table is already committed, but remaining FTS data isn't yet,
leading to issues in the scenarios described above - the
server terminating between the commits, or concurrent access
getting the intermediate state.

Fix:
When 'fts_cmp_set_sync_doc_id' is called from 'fts_sync_commit'
it will use the transaction provided by the caller.

Patch based on contribution by Tencent.

Change-Id: I65fa5702db5e7b6b2004a7311a6b0aa97449034f
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/a7e0c4190cb39f0b3bab6dea1cdc6ad56fb9bd88
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34929814