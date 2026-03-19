# Patch Context: MYSQL-GH-8322cad0150b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8322cad0150bf1389bb4a3344772ef1bd30c0b36

### Commit Message
```
[PATCH] Reverted a temporary workaround for bug #56405 "Deadlock in
 the MDL deadlock detector".

It is no longer needed as a better fix for this bug has
been pushed.
---
 .../perfschema/r/dml_setup_instruments.result |  2 +-
 sql/mdl.cc                                    | 34 ++++++-------------
 sql/mdl.h                                     | 16 +--------
 sql/sql_base.cc                               | 10 ++----
 sql/sql_base.h                                |  2 --
 sql/table.cc                                  | 33 ------------------
 6 files changed, 14 insertions(+), 83 deletions(-)
```

### File: `mysql-test/suite/perfschema/r/dml_setup_instruments.result`

**Changed lines:**
```diff
-wait/synch/mutex/sql/LOCK_dd_owns_lock_open	YES	YES
+wait/synch/mutex/sql/LOCK_delayed_create	YES	YES
```

### File: `sql/mdl.cc`

**Changed lines:**
```diff
+      m_current_search_depth(0),
-
-  void abort_traversal(MDL_context *node);
+  /** Set to the 0 at start. Increased whenever
+    we descend into another MDL context (aka traverse to the next
+    wait-for graph node). When MAX_SEARCH_DEPTH is reached, we
+    assume that a deadlock is found, even if we have not found a
+    loop.
+  */
+  uint m_current_search_depth;
-  m_found_deadlock= m_current_search_depth >= MAX_SEARCH_DEPTH;
+  m_found_deadlock= ++m_current_search_depth >= MAX_SEARCH_DEPTH;
+  --m_current_search_depth;
-/**
-  Abort traversal of a wait-for graph and report a deadlock.
-
-  @param node Node which we were about to visit when abort
-              was initiated.
-*/
-
-void Deadlock_detection_visitor::abort_traversal(MDL_context *node)
-{
-  DBUG_ASSERT(! m_victim);
-  m_found_deadlock= TRUE;
-  opt_change_victim_to(node);
-}
-
-
-  ++gvisitor->m_current_search_depth;
-
-  {
-    --gvisitor->m_current_search_depth;
-  }
-  --gvisitor->m_current_search_depth;
```

### File: `sql/mdl.h`

**Changed lines:**
```diff
-  MDL_wait_for_graph_visitor() :m_lock_open_count(0),
-                                m_current_search_depth(0)
-  { }
-  virtual void abort_traversal(MDL_context *node) = 0;
+  MDL_wait_for_graph_visitor() :m_lock_open_count(0) {}
-  /**
-    Set to the 0 at start. Increased whenever
-    we descend into another MDL context (aka traverse to the next
-    wait-for graph node). When MAX_SEARCH_DEPTH is reached, we
-    assume that a deadlock is found, even if we have not found a
-    loop.
-
-    XXX: This member belongs to this class only temporarily until
-         bug #56405 is fixed.
-  */
-  uint m_current_search_depth;
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
-mysql_mutex_t LOCK_dd_owns_lock_open;
-uint dd_owns_lock_open= 0;
-static PSI_mutex_key key_LOCK_open, key_LOCK_dd_owns_lock_open;
+static PSI_mutex_key key_LOCK_open;
-  { &key_LOCK_open, "LOCK_open", PSI_FLAG_GLOBAL },
-  { &key_LOCK_dd_owns_lock_open, "LOCK_dd_owns_lock_open", PSI_FLAG_GLOBAL }
+  { &key_LOCK_open, "LOCK_open", PSI_FLAG_GLOBAL }
-  mysql_mutex_init(key_LOCK_dd_owns_lock_open, &LOCK_dd_owns_lock_open,
-                   MY_MUTEX_INIT_FAST);
-    mysql_mutex_destroy(&LOCK_dd_owns_lock_open);
```

### File: `sql/sql_base.h`

**Changed lines:**
```diff
-extern mysql_mutex_t LOCK_dd_owns_lock_open;
-extern uint dd_owns_lock_open;
```

### File: `sql/table.cc`

**Changed lines:**
```diff
-  {
-    /*
-      To circumvent bug #56405 "Deadlock in the MDL deadlock detector"
-      we don't try to lock LOCK_open mutex if some thread doing
-      deadlock detection already owns it and current search depth is
-      greater than 0. Instead we report a deadlock.
-
-      TODO/FIXME: The proper fix for this bug is to use rwlocks for
-                  protection of table shares/instead of LOCK_open.
-                  Unfortunately it requires more effort/has significant
-                  performance effect.
-    */
-    mysql_mutex_lock(&LOCK_dd_owns_lock_open);
-    if (gvisitor->m_current_search_depth > 0 && dd_owns_lock_open > 0)
-    {
-      mysql_mutex_unlock(&LOCK_dd_owns_lock_open);
-      --gvisitor->m_lock_open_count;
-      gvisitor->abort_traversal(src_ctx);
-      return TRUE;
-    }
-    ++dd_owns_lock_open;
-    mysql_mutex_unlock(&LOCK_dd_owns_lock_open);
-  }
-  ++gvisitor->m_current_search_depth;
-  {
-    --gvisitor->m_current_search_depth;
-  }
-  --gvisitor->m_current_search_depth;
-  {
-    mysql_mutex_lock(&LOCK_dd_owns_lock_open);
-    --dd_owns_lock_open;
-    mysql_mutex_unlock(&LOCK_dd_owns_lock_open);
-  }
```
