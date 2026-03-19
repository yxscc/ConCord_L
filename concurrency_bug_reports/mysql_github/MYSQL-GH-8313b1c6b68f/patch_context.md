# Patch Context: MYSQL-GH-8313b1c6b68f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8313b1c6b68f87623348c4e554affe06f2d1a795

### Commit Message
```
[PATCH] Bug#37993583: Avoid exclusive MDL during secondary load
 [noclose]

Issue: EXCLUSIVE MDL during secondary_load is too restrictive and
creates performance issues in the presence of long running queries: the
load needs to wait for the running query to complete, in the meantime
more queries may be admitted at InnoDB and the system can give the false
impression that is hung.

Fix: Apply the fix of Bug#32508608, where instead of an EXCLUSIVE MDL,
we get a SHARED_NO_WRITE lock. This patch was reverted due to some wrong
behavior of SecondaryEngine's Global State. However, there is no strong
evidence that Bug#32508608 was the culprit and the issue cannot be
reproduced in current trunk.

The solution of Bug#32508608 was still taking a XMDL at the end of the
load in order to purge TDC. However, the only thing that secondary_load
modifies in the TABLE_SHARE is the secondary_load flag. The modification
of this flag does not take place during recovery and during self load,
allowing us to skip TDC removal and completely avoid the XMDL for these
cases.

Change-Id: I821fd6389e148ca0401cbce1ef851d5a326aedc6
---
 .../secondary_engine/r/load_debug.result      | 40 +++++++++++
 .../suite/secondary_engine/t/load_debug.test  | 50 ++++++++++++++
 sql/sql_table.cc                              | 68 ++++++++++++-------
 3 files changed, 133 insertions(+), 25 deletions(-)
 create mode 100644 mysql-test/suite/secondary_engine/r/load_debug.result
 create mode 100644 mysql-test/suite/secondary_engine/t/load_debug.test
```

### File: `mysql-test/suite/secondary_engine/r/load_debug.result`

**Changed lines:**
```diff
+#
+# Bug#37993583: Avoid exclusive MDL during secondary load
+#
+CREATE TABLE t1 (a INT) SECONDARY_ENGINE MOCK;
+INSERT INTO t1 VALUES (1),(2),(3);
+# Starting reader connection
+# Run query which will block while holding shared MDL
+SET DEBUG_SYNC="after_open_table_mdl_shared SIGNAL holding_shared_mdl WAIT_FOR finish_select";
+SELECT * FROM t1;
+# Switch to default connection
+# Wait until reader has acquired shared MDL
+SET DEBUG_SYNC="now WAIT_FOR holding_shared_mdl";
+# Verify that load can proceed to the point where it needs to
+# upgrade to X-MDL, and then signal the reader con to proceed
+SET DEBUG_SYNC="secload_upgrade_mdl_x SIGNAL finish_select";
+ALTER TABLE t1 SECONDARY_LOAD;
+SET DEBUG_SYNC="RESET";
+# Switch to reader con and wait for query to complete
+a
+# Switch to default connection
+# Test error handling in secondary unload
+SET DEBUG="+d,sim_secunload_fail";
+ALTER TABLE t1 SECONDARY_UNLOAD;
+ERROR HY000: Secondary engine operation failed. Simulated failure of secondary_unload().
+SET DEBUG="-d,sim_secunload_fail";
+SELECT * FROM t1;
+a
+ALTER TABLE t1 SECONDARY_UNLOAD;
+# Test error handling in secondary unload
+SET DEBUG="+d,sim_secload_fail";
+ALTER TABLE t1 SECONDARY_LOAD;
+ERROR HY000: Secondary engine operation failed. Simulated failure of secondary_load().
+SET DEBUG="-d,sim_secload_fail";
+SELECT * FROM t1;
+a
+1
+2
+3
+# Cleanup
+DROP TABLE t1;
```

### File: `mysql-test/suite/secondary_engine/t/load_debug.test`

**Changed lines:**
```diff
+--source include/have_debug.inc
+--disable_query_log
+eval INSTALL PLUGIN mock SONAME '$MOCK_PLUGIN';
+--enable_query_log
+
+--echo #
+--echo # Bug#37993583: Avoid exclusive MDL during secondary load
+--echo #
+CREATE TABLE t1 (a INT) SECONDARY_ENGINE MOCK;
+INSERT INTO t1 VALUES (1),(2),(3);
+
+--echo # Starting reader connection
+connect(reader,localhost,root,,);
+--echo # Run query which will block while holding shared MDL
+SET DEBUG_SYNC="after_open_table_mdl_shared SIGNAL holding_shared_mdl WAIT_FOR finish_select";
+--send SELECT * FROM t1
+--echo # Switch to default connection
+connection default;
+--echo # Wait until reader has acquired shared MDL
+SET DEBUG_SYNC="now WAIT_FOR holding_shared_mdl";
+--echo # Verify that load can proceed to the point where it needs to
+--echo # upgrade to X-MDL, and then signal the reader con to proceed
+SET DEBUG_SYNC="secload_upgrade_mdl_x SIGNAL finish_select";
+ALTER TABLE t1 SECONDARY_LOAD;
+SET DEBUG_SYNC="RESET";
+--echo # Switch to reader con and wait for query to complete
+connection reader;
+--reap
+disconnect reader;
+--source include/wait_until_disconnected.inc
+--echo # Switch to default connection
+connection default;
+--echo # Test error handling in secondary unload
+SET DEBUG="+d,sim_secunload_fail";
+--error ER_SECONDARY_ENGINE
+ALTER TABLE t1 SECONDARY_UNLOAD;
+SET DEBUG="-d,sim_secunload_fail";
+SELECT * FROM t1;
+ALTER TABLE t1 SECONDARY_UNLOAD;
+--echo # Test error handling in secondary unload
+SET DEBUG="+d,sim_secload_fail";
+--error ER_SECONDARY_ENGINE
+ALTER TABLE t1 SECONDARY_LOAD;
+SET DEBUG="-d,sim_secload_fail";
+SELECT * FROM t1;
+--echo # Cleanup
+DROP TABLE t1;
+--disable_query_log
+UNINSTALL PLUGIN mock;
+--enable_query_log
```

### File: `sql/sql_table.cc`

**Changed lines:**
```diff
-      MDL_key::TABLE, table.s->db.str, table.s->table_name.str, MDL_EXCLUSIVE));
+      MDL_key::TABLE, table.s->db.str, table.s->table_name.str,
+      MDL_SHARED_NO_WRITE));
-  table_list->mdl_request.set_type(MDL_EXCLUSIVE);
+  const bool is_load = m_alter_info->flags & Alter_info::ALTER_SECONDARY_LOAD;
+  // SECONDARY_LOAD operation requires SNW MDL for its initial phase, which is
+  // downgraded to SU lock (by RAPID SE) and eventually upgraded to X lock (by
+  // SQL-layer) before updating Table Definition Cache.
+  const enum_mdl_type mdl_type = is_load ? MDL_SHARED_NO_WRITE : MDL_EXCLUSIVE;
+
+  table_list->mdl_request.set_type(mdl_type);
+  // SECONDARY_LOAD/SECONDARY_UNLOAD requires a secondary engine.
+  if (!table_list->table->s->has_secondary_engine()) {
+    my_error(ER_SECONDARY_ENGINE, MYF(0), "No secondary engine defined");
+    return true;
+  }
+  if (!is_load && secondary_engine_lock_tables_mode(*thd)) {
+    if (thd->mdl_context.upgrade_shared_lock(table_list->table->mdl_ticket,
+                                             mdl_type,
+                                             thd->variables.lock_wait_timeout))
+      return true;
+  }
+  assert(thd->mdl_context.owns_equal_or_stronger_lock(
+      MDL_key::TABLE, table_list->db, table_list->table_name, mdl_type));
+  MDL_ticket *mdl_ticket = table_list->table->mdl_ticket;
+  auto downgrade_guard = create_scope_guard([mdl_ticket, thd] {
+    // Under LOCK TABLES, downgrade to MDL_SHARED_NO_READ_WRITE after all
+    // operations have completed.
+    if (secondary_engine_lock_tables_mode(*thd)) {
+      mdl_ticket->downgrade_lock(MDL_SHARED_NO_READ_WRITE);
+    }
+  });
+
-  // SECONDARY_LOAD/SECONDARY_UNLOAD requires a secondary engine.
-  if (!table_list->table->s->has_secondary_engine()) {
-    my_error(ER_SECONDARY_ENGINE, MYF(0), "No secondary engine defined");
-    return true;
-  }
-
-  MDL_ticket *mdl_ticket = table_list->table->mdl_ticket;
-
-  auto downgrade_guard = create_scope_guard([mdl_ticket, thd] {
-    // Under LOCK TABLES, downgrade to MDL_SHARED_NO_READ_WRITE after all
-    // operations have completed.
-    if (secondary_engine_lock_tables_mode(*thd)) {
-      mdl_ticket->downgrade_lock(MDL_SHARED_NO_READ_WRITE);
-    }
-  });
-  if (thd->mdl_context.upgrade_shared_lock(mdl_ticket, MDL_EXCLUSIVE,
-                                           thd->variables.lock_wait_timeout))
... (truncated)
```
