# Patch Context: MYSQL-GH-e12a310892df

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e12a310892df5a40732ed0fdedd893cd063cd656

### Commit Message
```
[PATCH] Bug#37792010: read from performance_schema.data_locks causes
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
---
 storage/innobase/fts/fts0fts.cc | 11 ++++++++---
 1 file changed, 8 insertions(+), 3 deletions(-)
```

### File: `storage/innobase/fts/fts0fts.cc`

**Changed lines:**
```diff
-    dict_mem_table_add_col(new_table, heap, "key", DATA_VARCHAR, 0,
-                           FTS_CONFIG_TABLE_KEY_COL_LEN, true);
+    dict_mem_table_add_col(
+        new_table, heap, "key", DATA_VARCHAR,
+        dtype_form_prtype(DATA_VARCHAR, data_mysql_default_charset_coll),
+        FTS_CONFIG_TABLE_KEY_COL_LEN, true);
-                           DATA_NOT_NULL, FTS_CONFIG_TABLE_VALUE_COL_LEN, true);
+                           dtype_form_prtype(DATA_NOT_NULL | DATA_VARCHAR,
+                                             data_mysql_default_charset_coll),
+                           FTS_CONFIG_TABLE_VALUE_COL_LEN, true);
+      DEBUG_SYNC_C("fts_before_stopword_commit");
```
