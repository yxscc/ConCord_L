# Patch Context: MYSQL-GH-31c0adfa2bc3

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/31c0adfa2bc3c3891ad49041e261c86ca486ebd6

### Commit Message
```
[PATCH] Bug#34930219 Missing synchronization of access to
 THD::m_protocol causing SIGSEGV

A stack allocated protocol instance was popped while i_s.processlist was
about to check whether the client connection was still alive. When the
protocol instance went out of scope, the call to connection_alive() accessed
an invalid pointer, causing SIGSEGV.

The fix is to cache the return value from the current protocol's
connection_alive() method when pushing, popping or getting the protocol.
This might leave results that are slightly out of sync with reality, but
a better synchronization is likely to cause performance degradation.

Change-Id: I3d512fadaa0df145af3f25d4cc03fa20143c5310
(cherry picked from commit 99c1919e0596bb6fe0292e602299e6da880fa352)
---
 .../x/r/information_schema_processlist.result | 34 ++++++++++
 .../x/t/information_schema_processlist.test   | 67 +++++++++++++++++++
 .../test_sql_sleep_is_connected.cc            | 10 +++
 sql/mdl.h                                     |  2 +-
 sql/mdl_context_backup.cc                     |  2 +-
 sql/protocol_callback.cc                      |  5 +-
 sql/sql_class.cc                              | 25 ++++++-
 sql/sql_class.h                               | 17 +++--
 sql/sql_show.cc                               | 37 +++++-----
 sql/srv_session.cc                            |  1 +
 unittest/gunit/test_mdl_context_owner.h       |  2 +-
 11 files changed, 174 insertions(+), 28 deletions(-)
 create mode 100644 mysql-test/suite/x/r/information_schema_processlist.result
 create mode 100644 mysql-test/suite/x/t/information_schema_processlist.test
```

### File: `mysql-test/suite/x/r/information_schema_processlist.result`

**Changed lines:**
```diff
+# I. Reproduce race condition between popping the protocol and selecting
+#    from I_S processlist (Bug#34930219):
+# 1. Create X Protocol session (X1) using "x_root" account and hang it
+#    before popping the protocol (sync point: wait_before_popping_protocol)
+# 2. Create classic protocol session(C1) and list all sessions,
+#    hang it at sync point 'wait_before_returning_protocol'.
+# 3. Wait until C1 is at the expected sync point, then wakeup X1.
+
+
+#
+# Connect X1, send signal.
+
+#
+# Connect Cl, wait for signal.
+SET DEBUG_SYNC= 'now WAIT_FOR waiting_popping';
+
+#
+# Use C1 and list all sessions, wait before returning the protocol.
+SET DEBUG_SYNC= 'wait_before_checking_alive SIGNAL waiting_checking WAIT_FOR continue_checking';
+SELECT COUNT(*) > 0 from information_schema.processlist;
+
+#
+# From the default connection, wait for threads being halted, then
+# let both clients continue.
+SET DEBUG_SYNC= 'now WAIT_FOR waiting_checking';
+SET DEBUG_SYNC= 'now SIGNAL continue_popping';
+SET DEBUG_SYNC= 'now SIGNAL continue_checking';
+
+#
+# Go back to C1 and reap.
+COUNT(*) > 0
+1
+Warnings:
+Warning	1287	'INFORMATION_SCHEMA.PROCESSLIST' is deprecated and will be removed in a future release. Please use performance_schema.processlist instead
```

### File: `mysql-test/suite/x/t/information_schema_processlist.test`

**Changed lines:**
```diff
+# This test is created to reproduce a race condition where the session is popping
+# the protocol while I_S processlist is accessing the protocol pointer.
+
+--source include/have_debug_sync.inc
+--source include/have_debug.inc
+
+--source include/xplugin_preamble.inc
+--source include/xplugin_create_user.inc
+
+--echo # I. Reproduce race condition between popping the protocol and selecting
+--echo #    from I_S processlist (Bug#34930219):
+--echo # 1. Create X Protocol session (X1) using "x_root" account and hang it
+--echo #    before popping the protocol (sync point: wait_before_popping_protocol)
+--echo # 2. Create classic protocol session(C1) and list all sessions,
+--echo #    hang it at sync point 'wait_before_returning_protocol'.
+--echo # 3. Wait until C1 is at the expected sync point, then wakeup X1.
+--echo
+
+## Test setup.
+--let $xtest_file= $MYSQL_TMP_DIR/is_processlist_mysqlx.xpl
+--write_file $xtest_file
+
+SET DEBUG_SYNC= 'wait_before_popping_protocol SIGNAL waiting_popping WAIT_FOR continue_popping';
+SELECT 1;
+EOF
+
+## Start the X client.
+--echo
+--echo #
+--echo # Connect X1, send signal.
+--exec_in_background $MYSQLXTEST -ux_root --password='' --file=$xtest_file 2>&1
+
+## Connect C1
+--echo
+--echo #
+--echo # Connect Cl, wait for signal.
+--connect(con1,localhost,root,,)
+SET DEBUG_SYNC= 'now WAIT_FOR waiting_popping';
+
+## Let C1 wait while returning the protocol.
+--echo
+--echo #
+--echo # Use C1 and list all sessions, wait before returning the protocol.
+SET DEBUG_SYNC= 'wait_before_checking_alive SIGNAL waiting_checking WAIT_FOR continue_checking';
+send SELECT COUNT(*) > 0 from information_schema.processlist;
+
+## Both C1 and X1 are now halted. First let X1 continue, then C1.
+--echo
+--echo #
+--echo # From the default connection, wait for threads being halted, then
... (truncated)
```

### File: `plugin/test_service_sql_api/test_sql_sleep_is_connected.cc`

**Changed lines:**
```diff
+  int is_disconnected_calls{2};  // Calls after disconnect.
+  int is_preamble_calls{4};      // Calls before starting query.
+    // Patch for bug#34930219 changes the way connection_alive() is called.
+    // Hence, we must adjust the expected number of calls.
+    if (cbd->is_preamble_calls-- > 0) return true;
+    if (cbd->is_connected_calls == 0 && cbd->is_disconnected_calls > 0) {
+      cbd->is_disconnected_calls--;
+      return false;
+    }
+
```

### File: `sql/mdl.h`

**Changed lines:**
```diff
-  virtual bool is_connected() = 0;
+  virtual bool is_connected(bool = false) = 0;
```

### File: `sql/mdl_context_backup.cc`

**Changed lines:**
```diff
-  bool is_connected() override { return true; }
+  bool is_connected(bool = false) override { return true; }
```

### File: `sql/protocol_callback.cc`

**Changed lines:**
```diff
+#include "sql/debug_sync.h"
-  if (callbacks.connection_alive)
+  if (callbacks.connection_alive) {
+    DEBUG_SYNC(current_thd, "wait_before_checking_alive");
+  }
```

### File: `sql/sql_class.cc`

**Changed lines:**
```diff
+  m_cached_is_connection_alive.store(m_protocol->connection_alive());
-bool THD::is_connected() {
+bool THD::is_connected(bool use_cached_connection_alive) {
+  /*
+    In some situations, e.g. when generating information_schema.processlist,
+    we can live with a cached value to avoid introducing mutex usage.
+  */
+  if (use_cached_connection_alive) {
+    DEBUG_SYNC(current_thd, "wait_before_checking_alive");
+    return m_cached_is_connection_alive.load();
+  }
+
+Protocol *THD::get_protocol() {
+  m_cached_is_connection_alive.store(m_protocol->connection_alive());
+  return m_protocol;
+}
+
+Protocol_classic *THD::get_protocol_classic() {
+  assert(is_classic_protocol());
+  m_cached_is_connection_alive.store(m_protocol->connection_alive());
+  return pointer_cast<Protocol_classic *>(m_protocol);
+}
+
+  m_cached_is_connection_alive.store(m_protocol->connection_alive());
+  m_cached_is_connection_alive.store(m_protocol->connection_alive());
```

### File: `sql/sql_class.h`

**Changed lines:**
```diff
+  /**
+    Keep a cached value saying whether the connection is alive. Update when
+    pushing, popping or getting the protocol. Used by
+    information_schema.processlist to avoid locking mutexes that might
+    affect performance.
+  */
+  std::atomic<bool> m_cached_is_connection_alive;
+
-  Protocol *get_protocol() { return m_protocol; }
+  Protocol *get_protocol();
-  Protocol_classic *get_protocol_classic() {
-    assert(is_classic_protocol());
-    return pointer_cast<Protocol_classic *>(m_protocol);
-  }
+  Protocol_classic *get_protocol_classic();
-  bool is_connected() final;
+  bool is_connected(bool use_cached_connection_alive = false) final;
```

### File: `sql/sql_show.cc`

**Changed lines:**
```diff
-      {
-        MUTEX_LOCK(grd, &inspect_thd->LOCK_thd_protocol);
-
-        if ((!(inspect_thd->get_protocol() &&
-               inspect_thd->get_protocol()->connection_alive()) &&
-             !inspect_thd->system_thread) ||
-            (m_user && (inspect_thd->system_thread || !inspect_sctx_user.str ||
-                        strcmp(inspect_sctx_user.str, m_user)))) {
-          return;
-        }
+      /*
+        Since we only access a cached value of connection_alive, which is
+        also an atomic, we do not need to lock LOCK_thd_protocol here. We
+        may get a value that is slightly outdated, but we will not get a crash
+        due to reading invalid memory at least.
+      */
+      if (!inspect_thd->is_connected(true) ||
+          (m_user && (inspect_thd->system_thread || !inspect_sctx_user.str ||
+                      strcmp(inspect_sctx_user.str, m_user)))) {
+        return;
-      {
-        MUTEX_LOCK(grd, &inspect_thd->LOCK_thd_protocol);
-        if ((!inspect_thd->get_protocol()->connection_alive() &&
-             !inspect_thd->system_thread) ||
-            (user && (inspect_thd->system_thread || !inspect_sctx_user.str ||
-                      strcmp(inspect_sctx_user.str, user))))
-          return;
+      /*
+        Since we only access a cached value of connection_alive, which is
+        also an atomic, we do not need to lock LOCK_thd_protocol here. We
+        may get a value that is slightly outdated, but we will not get a crash
+        due to reading invalid memory at least.
+      */
+      if (!inspect_thd->is_connected(true) ||
+          (user && (inspect_thd->system_thread || !inspect_sctx_user.str ||
+                    strcmp(inspect_sctx_user.str, user)))) {
+        return;
```

### File: `sql/srv_session.cc`

**Changed lines:**
```diff
+  DEBUG_SYNC(m_thd, "wait_before_popping_protocol");
```

### File: `unittest/gunit/test_mdl_context_owner.h`

**Changed lines:**
```diff
-  bool is_connected() override { return true; }
+  bool is_connected(bool = false) override { return true; }
```
