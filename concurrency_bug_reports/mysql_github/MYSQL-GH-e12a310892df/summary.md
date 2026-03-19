# MYSQL-GH-e12a310892df - MySQL GitHub Commit

## Title
Bug#37792010: read from performance_schema.data_locks causes

- **SHA**: `e12a310892df5a40732ed0fdedd893cd063cd656`
- **Author**: Nisha  Gopalakrishnan
- **Date**: 2025-06-26T03:49:34.000+02:00
- **Bug ID**: 37792010
- **Search Query**: concurrent access

## Commit Message
```
Bug#37792010: read from performance_schema.data_locks causes
              the server to exit abnormally

Symptom:

SQL statements that modify the internal FTS(full text search)
config table(like OPTIMIZE, REPLACE..) may lead to an
unexpected server exit if a concurrent query is accessing the
performance_schema.data_locks.

Analysis:

The FTS config table(fts_xxx_config) uses VARCHAR columns
(key, value) to store FTS metadata(like stopword settings
...). These columns are not initialized with a proper
prtype. So during certain operations( like REPLACE,
OPTIMIZE..) if a concurrent query accesses the
performance_schema.data_locks, it may attempt attempt to
format these column values resulting in an unexpected
server exit.

Fix:

The fix ensures the internal FTS config VARCHAR columns
are intialized with valid PR type during the internal
table creation. This prevents the server exit while
concurrently accessing the table when running query
to access performance_schema.data_locks.

Change-Id: I2ce603b39bd48b1f43038e11a6aabc905225d741
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/e12a310892df5a40732ed0fdedd893cd063cd656
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37792010