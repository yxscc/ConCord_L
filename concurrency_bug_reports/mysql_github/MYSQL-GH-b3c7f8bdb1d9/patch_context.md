# Patch Context: MYSQL-GH-b3c7f8bdb1d9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b3c7f8bdb1d94397e589f760de74fb5d188f4581

### Commit Message
```
[PATCH] BUG#37986380: REQUIRE_TABLE_PRIMARY_KEY_CHECK = GENERATE
          breaks CREATE TABLE ... AS SELECT

DESCRIPTION:
===========
CREATE TABLE ... START TRANSACTION was incorrectly written
to binary log when sql_generate_invisible_primary_key was
enabled. As a result, replication of such statements failed
with error when applied on replica.

ANALYSIS:
=========
When binlogging a 'CREATE TABLE' query, store_create_info()
is called if the query needs to be rewritten before
binlogging. store_create_info() will build the CREATE TABLE
statement. For eg, a CTAS query needs to be binlogged in the
below format:
BEGIN
CREATE TABLE t1 (c1 INT) START TRANSACTION
Write_rows events on t1
COMMIT

Consider the query:
CREATE TABLE t1(c1 INT) START TRANSACTION;

With sql_generate_invisible_primary_key disabled, the query
will be binlogged as is.
With sql_generate_invisible_primary_key enabled, the CREATE
TABLE statement needs to be rewritten by including the
generated primary key information in the table metadata. In
store_create_info(), while checking if 'START TRANSACTION'
clause needs to be added, the current handling only checks
if the query is a CTAS and if the SE supports atomic DDL.
Thus, we miss appending the 'START TRANSACTION' clause for
the above query. As a result, on replica, when the applier
tries to execute the CREATE TABLE statement, an error is
reported since it is an implicit-committing statement in the
middle of a transaction that has an assigned GTID.

FIX:
====
Added a check to ensure 'START TRANSACTION' clause is
appended to the binlogged statement for 'CREATE TABLE ...
START TRANSACTION' query when
sql_generate_invisible_primary_key is enabled.

Change-Id: I05e2a35d9d8c129193f01cf9187ca39eeccf4a73
---
 sql/sql_show.cc | 21 +++++++++++++++++----
 1 file changed, 17 insertions(+), 4 deletions(-)
```

### File: `sql/sql_show.cc`

**Changed lines:**
```diff
-    Append START TRANSACTION for CREATE SELECT on SE supporting atomic DDL.
-    This is done only while binlogging CREATE TABLE AS SELECT.
+    Append START TRANSACTION clause for:
+    a. CREATE TABLE AS SELECT if the SE supports atomic DDL.
+    b. CREATE TABLE ... START TRANSACTION
+      - HA_CREATE_INFO::m_transactional_ddl indicates if the table should be
+        created and not committed at the end of the statement. This flag is
+        set for CREATE TABLE ... START TRANSACTION statement only.
+
+    These checks also ensure we do not append 'START TRANSACTION' clause for
+    'SHOW CREATE TABLE' query or the normal 'CREATE TABLE' query without the
+    'START TRANSACTION' clause where the query needs to be rewritten (for eg:
+    adding GIPK information on a table without primary key when
+    sql_generate_invisible_primary_key is enabled).
-  if (!thd->lex->query_block->field_list_is_empty() &&
-      (create_info_arg->db_type->flags & HTON_SUPPORTS_ATOMIC_DDL)) {
+  if ((!thd->lex->query_block->field_list_is_empty()  // contains SELECT clause
+       &&
+       (create_info_arg->db_type->flags & HTON_SUPPORTS_ATOMIC_DDL))  // case a
+      || (create_info_arg && create_info_arg->m_transactional_ddl)    // case b
+  ) {
```
