# Patch Context: MYSQL-GH-285d89275221

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/285d892752217390cdb983401fbc3eb2695f9324

### Commit Message
```
[PATCH] Bug#37480474  Debug ut_error in
 dd_is_table_in_encrypted_tablespace for discarded tablespace

Symptom:
Sometimes an operation which opens a table for which the tablespace has
been discarded will terminate the server in debug builds.

Cause:
When a table is opened, ha_innobase::open calls
dd_is_table_in_encrypted_tablespace, which attempts to obtain information
about the tablespace. When the tablespace has been discarded, it is not
present in the filesystem, and subsequently the relevant entry is removed
from InnoDB's cache. In this case the lookup falls back on the data
dictionary, which normally holds information about discarded tablespaces.
However if the table is opened while an action is being performed which
triggers a rebuild, even though there is no actual tablespace to rebuild,
the process still updates the data dictionary by removing the old entry
for the tablespace and inserting a new one. This operation is performed in
stages, where the old tablespace is first marked for deletion, then MDL
is downgraded to allow concurrent access to the table while it's being
rebuilt. When this happens, attempts to find the DD row for the tablespace
using READ_UNCOMMITTED isolation level (because that's what the function
Dictionary_client::acquire_uncached_uncommitted_impl<dd:Tablespace>, which
is called for this lookup, uses) will fail to find the row for the
tablespace.

Fix:
Check if the tablespace is discarded and short-circuit before attempting to
retrieve the tablespace object. The check for tablespace encryption is not
needed in this case anyway as the whole condition requires the tablespace
not to be discarded.

Change-Id: Id0ee0b311d07596a5bfd1a6385d7efd40b68b656
---
 ...sing_table_during_fulltext_creation.result | 27 ++++++++++
 ...essing_table_during_fulltext_creation.test | 49 +++++++++++++++++++
 storage/innobase/handler/ha_innodb.cc         |  5 +-
 3 files changed, 79 insertions(+), 2 deletions(-)
 create mode 100644 mysql-test/suite/innodb/r/acces
```

### File: `mysql-test/suite/innodb/r/accessing_table_during_fulltext_creation.result`

**Changed lines:**
```diff
+CREATE TABLE t1 (c1 INT, c2 TEXT);
+INSERT INTO t1 VALUES (1, "one"), (2, "two"), (3, "three");
+SET DEBUG_SYNC = 'alter_table_inplace_after_lock_downgrade SIGNAL downgraded WAIT_FOR can_go';
+CREATE FULLTEXT INDEX ind ON t1 ( c2 );;
+SET DEBUG_SYNC = 'now WAIT_FOR downgraded';
+SELECT * FROM t1;
+c1	c2
+1	one
+2	two
+3	three
+SET DEBUG_SYNC = 'now SIGNAL can_go';
+Warnings:
+Warning	124	InnoDB rebuilding table to add column FTS_DOC_ID
+DROP TABLE t1;
+call mtr.add_suppression("\\[Warning\\] .*MY-\\d+.* Cannot add field.*");
+CREATE TABLE t1 (c1 INT, c2 TEXT);
+ALTER TABLE t1 DISCARD TABLESPACE;
+SET DEBUG_SYNC = 'alter_table_inplace_after_lock_downgrade SIGNAL downgraded WAIT_FOR can_go';
+CREATE FULLTEXT INDEX ind ON t1 ( c2 );;
+SET DEBUG_SYNC = 'now WAIT_FOR downgraded';
+SELECT * FROM t1;
+ERROR HY000: Tablespace is discarded for table, 't1'
+SET DEBUG_SYNC = 'now SIGNAL can_go';
+Warnings:
+Warning	124	InnoDB rebuilding table to add column FTS_DOC_ID
+Warning	1814	InnoDB: Tablespace is discarded for table, 't1'
+DROP TABLE t1;
```

### File: `mysql-test/suite/innodb/t/accessing_table_during_fulltext_creation.test`

**Changed lines:**
```diff
+# During FULLTEXT index creation the table is re-built, which causes
+# the tablespace to be momentarily deleted from the data dictionary.
+# There should be no impact on another session trying to concurrently
+# access the table.
+
+--source include/have_debug_sync.inc
+
+CREATE TABLE t1 (c1 INT, c2 TEXT);
+INSERT INTO t1 VALUES (1, "one"), (2, "two"), (3, "three");
+SET DEBUG_SYNC = 'alter_table_inplace_after_lock_downgrade SIGNAL downgraded WAIT_FOR can_go';
+--send CREATE FULLTEXT INDEX ind ON t1 ( c2 );
+--connect (con1,localhost,root,,)
+SET DEBUG_SYNC = 'now WAIT_FOR downgraded';
+SELECT * FROM t1;
+SET DEBUG_SYNC = 'now SIGNAL can_go';
+--connection default
+--reap
+DROP TABLE t1;
+
+# The scenario above may rely on the engine storing information about
+# tablespaces outside of data dictionary. This happens in InnoDB,
+# which maintains information about its use of the filesystem and
+# provides an internal API, which is often used in preference to
+# the data dictionary. However, when a tablespace is discarded, as
+# in the scenario below, it no longer resides in the filesystem, and
+# consequently the internal API cannot be used to access its
+# properties. In this case the code may fall back on lookking up the
+# data dictionary, so it is necessary to ensure that the temporary
+# removal due to rebuild does not impact the other session in this
+# scenario either.
+
+--disable_query_log
+call mtr.add_suppression("\\[Warning\\] \\[MY-011996\\] \\[InnoDB\\] Tablespace for table `[^`]*`.`t1` is set as discarded.");
+--enable_query_log
+
+call mtr.add_suppression("\\[Warning\\] .*MY-\\d+.* Cannot add field.*");
+CREATE TABLE t1 (c1 INT, c2 TEXT);
+ALTER TABLE t1 DISCARD TABLESPACE;
+SET DEBUG_SYNC = 'alter_table_inplace_after_lock_downgrade SIGNAL downgraded WAIT_FOR can_go';
+--send CREATE FULLTEXT INDEX ind ON t1 ( c2 );
+--connection con1
+SET DEBUG_SYNC = 'now WAIT_FOR downgraded';
+--error ER_TABLESPACE_DISCARDED
+SELECT * FROM t1;
+SET DEBUG_SYNC = 'now SIGNAL can_go';
+--connection default
+--reap
+DROP TABLE t1;
+
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-  if (ib_table != nullptr && dd_is_table_in_encrypted_tablespace(ib_table) &&
-      ib_table->ibd_file_missing && !dict_table_is_discarded(ib_table)) {
+  if (ib_table != nullptr && ib_table->ibd_file_missing &&
+      !dict_table_is_discarded(ib_table) &&
+      dd_is_table_in_encrypted_tablespace(ib_table)) {
```
