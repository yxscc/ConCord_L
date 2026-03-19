# Patch Context: MYSQL-GH-68b0bd0b9fad

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/68b0bd0b9fada9c751b977a090c6d20eeee9a1fb

### Commit Message
```
[PATCH] Bug#32104924: INNODB_UNDO.UNDO_DDL_RECOVER FAILS ON PB2

There is a race condition between the purge thread that is truncating an
undo space and a thread that does a select from information_schema.files.

The purge thread calls trx_purge_truncate_marked_undo() where it will get
and hold;
  1) an MDL on the space name and
  2) the undo::ddl_mutex
While holding those, it calls trx_purge_truncate_marked_undo_low().
This routine gets and releases undo::spaces->s_lock() and then the x_lock()
while marking the rsegs of the undo::Tablespace as 'empty' or 'active'
depending on whether this was an explicit truncation or an implicit one.

The next thing that trx_purge_truncate_marked_undo_low() does is update
DD:tablespace::state in a call to dd_tablespace_set_id_and_state().
This is a DD transaction which should prevent any other transaction
from reading this change until it is committed. Once it is committed,
the state change to 'empty' should be readable to other transactions.

Many testcases use mysql-test/include/wait_until_undo_space_is_empty.inc
which queries INFORMATION_SCHEMA.FILES in a loop so that as soon as the
undo space is empty, it can move on.  Then they often call DROP UNDO
TABLESPACE.  The testcase innodb_undo.undo_ddl_recover immediately tries
to display this empty state in a SELECT FROM INFORMATION_SCHEMA.FILES.
This fails to find the empty file sporadically on PB2 and when running
this test a large number of times in parallel.

The problem is that SELECTs from INFORMATION_SCHEMA.FILES use MVCC to
see the visible version of records selected from dd::tablespaces and
dd::tablespace_files. But when selecting records from INFORMATION_SCHEMA.
INNODB_TBALESPACES, MVCC is not used.

So the race condition happens when wait_until_undo_space_is_empty.inc
returns as soon as it reads 'state=empty' from i_s.innodb_tablespaces
and then that transaction is not committed until after the following
query for I_S.FILES is started.  The I_S.FILES query is looking at
t
```

### File: `mysql-test/include/wait_until_undo_space_is_empty.inc`

**Changed lines:**
```diff
-let $wait_condition = SELECT count(*) = 1 FROM INFORMATION_SCHEMA.INNODB_TABLESPACES
-                      WHERE NAME = '$inactive_undo_space' AND STATE = 'empty';
+let $wait_condition = SELECT STATE = 'empty' FROM INFORMATION_SCHEMA.INNODB_TABLESPACES
+                      WHERE NAME = '$inactive_undo_space';
-  let $repeat = 10;
+  let $repeat = 50;
```

### File: `mysql-test/suite/innodb/t/create_tablespace_debug.test`

**Changed lines:**
```diff
-call mtr.add_suppression("\\[ERROR\\].* Failed to delete the datafile of tablespace [0-9]+, file '.*s_def.ibd'!");
+call mtr.add_suppression("\\[ERROR\\].* Failed to delete the datafile of tablespace ID=[0-9]+, file '.*s_def.ibd'!");
```

### File: `mysql-test/suite/innodb_undo/r/undo_ddl_recover.result`

**Changed lines:**
```diff
-CREATE UNDO TABLESPACE undo_003 ADD DATAFILE '3.ibu';
+CREATE UNDO TABLESPACE undo_003 ADD DATAFILE 'undo_003.ibu';
+#
+# Show that undo_003 exists and is empty.
+#
-undo_003	UNDO LOG	./3.ibu
+undo_003	UNDO LOG	./undo_003.ibu
+#
+# Show that undo_003 is fully dropped.
+#
+### Undo files in datadir ###
+undo_001
+undo_002
```

### File: `mysql-test/suite/innodb_undo/t/undo_ddl_recover.test`

**Changed lines:**
```diff
-CREATE UNDO TABLESPACE undo_003 ADD DATAFILE '3.ibu';
+CREATE UNDO TABLESPACE undo_003 ADD DATAFILE 'undo_003.ibu';
+--echo #
+--echo # Show that undo_003 exists and is empty.
+--echo #
+--echo #
+--echo # Show that undo_003 is fully dropped.
+--echo #
+let MYSQLD_DATADIR=`select @@datadir`;
+--echo ### Undo files in datadir ###
+--list_files $MYSQLD_DATADIR undo_0*
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-/**  Retrieve ha_tablespace_statistics for the tablespace */
-    return (true);
+    return (DD_FAILURE);
+  if (fsp_is_undo_tablespace(space_id)) {
+    /* Get the ddl_mutex so that if an undo truncation is happening by
+    the purge thread, it will complete before we continue.  */
+    mutex_enter(&undo::ddl_mutex);
+
+    /* When selecting information_schema.files, no MVCC is used.  So it is
+    possible to read an uncommitted DD record that indicates the undo
+    space is empty and shows the new space_id after a truncation.
+    Adjust for that possibility by always using the current space_id. */
+    undo::spaces->s_lock();
+    space_id_t undo_num = undo::id2num(space_id);
+    undo::Tablespace *undo_space = undo::spaces->find(undo_num);
+    if (undo_space != nullptr) {
+      space_id = undo_space->id();
+    }
+    undo::spaces->s_unlock();
+  }
+
-    return (true);
+    if (fsp_is_undo_tablespace(space_id)) {
+      mutex_exit(&undo::ddl_mutex);
+    }
+    return (DD_FAILURE);
-      return (false);
+      ut_ad(!fsp_is_undo_tablespace(space_id));
+      return (DD_SUCCESS);
-      if (fsp_is_undo_tablespace(space->id)) {
+      if (fsp_is_undo_tablespace(space_id)) {
-    return (true);
+    if (fsp_is_undo_tablespace(space_id)) {
+      mutex_exit(&undo::ddl_mutex);
+    }
+
+    return (DD_FAILURE);
-  return (false);
+  if (fsp_is_undo_tablespace(space_id)) {
+    mutex_exit(&undo::ddl_mutex);
+  }
+
+  return (DD_SUCCESS);
```

### File: `storage/innobase/log/log0ddl.cc`

**Changed lines:**
```diff
+    /* Serialize this delete with all undo tablespace DDLs. */
+    mutex_enter(&undo::ddl_mutex);
+
+
+    mutex_exit(&undo::ddl_mutex);
```

### File: `storage/innobase/row/row0mysql.cc`

**Changed lines:**
```diff
-      ib::info(ER_IB_MSG_989) << "Removed datafile " << filepath;
+      ib::info(ER_IB_MSG_989)
+          << "Removed datafile=" << filepath << ", space_id=" << space_id;
-          << "Failed to delete the datafile of"
-          << " tablespace " << space_id << ", file '" << filepath << "'!";
+          << "Failed to delete the datafile of tablespace ID=" << space_id
+          << ", file '" << filepath << "'!";
```

### File: `storage/innobase/trx/trx0purge.cc`

**Changed lines:**
```diff
-  undo_trunc->reset();
-
+  undo_trunc->reset();
+
```
