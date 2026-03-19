# Patch Context: MYSQL-GH-e9fea312871b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e9fea312871b2cc21f66fa926ae654716f83ef2f

### Commit Message
```
[PATCH] bug#16271657    3-WAY DEADLOCK ON SEMISYNC REPLICATION AND
 BINLOG ROTATE Bug#16491597    DEADLOCK WITH GROUP COMMIT

The 3-way deadlock is caused by the following scenario:
1) a client doing commit:
 holds LOCK_commit mutex
 waits position update from semisync slave in HOOK(after_commit) (waiting for thread 3)
2) a client rotating binlog:
 holds LOCK_log mutex
 waits LOCK_commit mutex (waiting for thread 1)
3) binlog_dump thread (mysql_binlog_send):
 waits LOCK_log (waiting for thread 2)
 can not send anything to slave
No update can be done until rpl_semi_sync_master_timeout passes.

To fix the problem, replacing LOCK_commit with a new mutex in
mysql_cond_wait(&m_prep_xids_cond, &LOCK_commit) when rotating
binlog, and decrementing the prepared XID counter after stotage
engine commit, and before invoke after_commit hook. Which also
improve the concurrency of group commit. We also resolved a
race condition problem from bitfield, which will cause the
problem described in Bug#16491597. And refactored related
code for adapting flush error and session attach error.
Incorrected PS keys assignment was fixed as well.
---
 sql/binlog.cc      | 168 ++++++++++++++++++++++++++++++++++-----------
 sql/binlog.h       |  18 ++++-
 sql/handler.cc     |  17 +++--
 sql/handler.h      |   2 +-
 sql/mysqld.cc      |   5 ++
 sql/mysqld.h       |   2 +
 sql/rpl_handler.cc |   4 +-
 sql/rpl_master.cc  |   7 +-
 sql/rpl_rli.cc     |   7 +-
 sql/sql_class.cc   |   4 +-
 sql/sql_class.h    |  53 +++++++++++---
 sql/sql_parse.cc   |   3 +-
 12 files changed, 223 insertions(+), 67 deletions(-)
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
+    /*
+      Simulate session attach error.
+    */
+    DBUG_EXECUTE_IF("simulate_session_attach_error",
+                    {
+                      if (rand() % 3 == 0)
+                        return 1;
+                    };);
+    mysql_mutex_destroy(&LOCK_xids);
+  mysql_mutex_init(m_key_LOCK_xids, &LOCK_xids, MY_MUTEX_INIT_FAST);
-  mysql_mutex_lock(&LOCK_commit);
+  DBUG_EXECUTE_IF("semi_sync_3-way_deadlock",
+                  DEBUG_SYNC(current_thd, "before_rotate_binlog"););
+  mysql_mutex_lock(&LOCK_xids);
-    - We release the LOCK_commit lock to allow sessions to commit,
-      hence decrease m_prep_xids
+    - We wait for storage engine commit, hence decrease m_prep_xids
-    mysql_cond_wait(&m_prep_xids_cond, &LOCK_commit);
+    mysql_cond_wait(&m_prep_xids_cond, &LOCK_xids);
+  mysql_mutex_unlock(&LOCK_xids);
+
-  mysql_mutex_assert_owner(&LOCK_commit);
-  mysql_mutex_unlock(&LOCK_commit);
+  DBUG_EXECUTE_IF("simulate_binlog_flush_error",
+                  {
+                    if (rand() % 3 == 0)
+                    {
+                      write_error=1;
+                      goto err;
+                    }
+                  };);
+
+  thd->commit_error= THD::CE_FLUSH_ERROR;
+
-    {
-      inc_prep_xids();
-      thd->transaction.flags.xid_written= true;
-    }
+      inc_prep_xids(thd);
-  int flush_error= 0;
+  int flush_error= 1;
-    if (flush_error == 0)
+    if (flush_error == 1)
-      if (flush_error == 0)
+      if (flush_error == 1)
-  @param flush_error Error code from flush operation.
-MYSQL_BIN_LOG::process_commit_stage_queue(THD *thd, THD *first,
-                                          int flush_error)
+MYSQL_BIN_LOG::process_commit_stage_queue(THD *thd, THD *first)
-    if (flush_error != 0)
... (truncated)
```

### File: `sql/binlog.h`

**Changed lines:**
```diff
+  /** The instrumentation key to use for @ LOCK_xids. */
+  PSI_mutex_key m_key_LOCK_xids;
+  mysql_mutex_t LOCK_xids;
-  void inc_prep_xids() {
+  void inc_prep_xids(THD *thd) {
+    thd->transaction.flags.xid_written= true;
-  void dec_prep_xids() {
+  void dec_prep_xids(THD *thd) {
+    thd->transaction.flags.xid_written= false;
+    {
+      mysql_mutex_lock(&LOCK_xids);
+      mysql_mutex_unlock(&LOCK_xids);
+    }
+                    PSI_mutex_key key_LOCK_xids,
+    m_key_LOCK_xids= key_LOCK_xids;
-  void process_commit_stage_queue(THD *thd, THD *queue, int flush_error);
+  void process_commit_stage_queue(THD *thd, THD *queue);
+  void process_after_commit_stage_queue(THD *thd, THD *first);
```

### File: `sql/handler.cc`

**Changed lines:**
```diff
+  @param[in]  run_after_commit
+                   True by default, otherwise, does not execute
+                   the after_commit hook in the function.
-int ha_commit_low(THD *thd, bool all)
+int ha_commit_low(THD *thd, bool all, bool run_after_commit)
-
-  /* If commit succeeded, we call the after_commit hook */
-  if (!error)
-    (void) RUN_HOOK(transaction, after_commit, (thd, all));
-
+  if (run_after_commit)
+  {
+    /* If commit succeeded, we call the after_commit hook */
+    if (!error)
+      (void) RUN_HOOK(transaction, after_commit, (thd, all));
+    thd->transaction.flags.run_hooks= false;
+  }
```

### File: `sql/handler.h`

**Changed lines:**
```diff
-int ha_commit_low(THD *thd, bool all);
+int ha_commit_low(THD *thd, bool all, bool run_after_commit= true);
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
+                             key_BINLOG_LOCK_xids,
+PSI_mutex_key key_BINLOG_LOCK_xids;
+PSI_mutex_key key_RELAYLOG_LOCK_xids;
+  { &key_BINLOG_LOCK_xids, "MYSQL_BIN_LOG::LOCK_xids", 0 },
+  { &key_RELAYLOG_LOCK_xids, "MYSQL_RELAY_LOG::LOCK_xids", 0},
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
+extern PSI_mutex_key key_BINLOG_LOCK_xids;
+extern PSI_mutex_key key_RELAYLOG_LOCK_xids;
```

### File: `sql/rpl_handler.cc`

**Changed lines:**
```diff
-  thd->get_trans_pos(&param.log_file, &param.log_pos);
+  thd->get_trans_fixed_pos(&param.log_file, &param.log_pos);
-  thd->get_trans_pos(&param.log_file, &param.log_pos);
+  thd->get_trans_fixed_pos(&param.log_file, &param.log_pos);
```

### File: `sql/rpl_master.cc`

**Changed lines:**
```diff
-
+    DBUG_EXECUTE_IF("semi_sync_3-way_deadlock",
+                    {
+                      const char act[]= "now wait_for signal.rotate_finished";
+                      DBUG_ASSERT(!debug_sync_set_action(current_thd,
+                                                         STRING_WITH_LEN(act)));
+                    };);
```

### File: `sql/rpl_rli.cc`

**Changed lines:**
```diff
-                         key_RELAYLOG_LOCK_log,
-                         key_RELAYLOG_LOCK_flush_queue,
+                         key_RELAYLOG_LOCK_done,
+                         key_RELAYLOG_LOCK_flush_queue,
+                         key_RELAYLOG_LOCK_log,
-                         key_RELAYLOG_LOCK_done,
+                         key_RELAYLOG_LOCK_xids,
```

### File: `sql/sql_class.cc`

**Changed lines:**
```diff
+   m_trans_fixed_log_file(NULL),
-  commit_error= 0;
+  commit_error= CE_NONE;
+    m_trans_fixed_log_file= NULL;
```

### File: `sql/sql_class.h`

**Changed lines:**
```diff
+  const char *m_trans_fixed_log_file;
+      We don't use bitfield any more in the struct. Modification will
+      be lost when concurrently updating multiple bit fields. It will
+      cause a race condition in a multi-threaded application. And we
+      already caught a race condition case between xid_written and
+      ready_preempt in MYSQL_BIN_LOG::ordered_commit.
-      bool enabled:1;                   // see ha_enable_transaction()
-      bool pending:1;                   // Is the transaction commit pending?
-      bool xid_written:1;               // The session wrote an XID
-      bool real_commit:1;               // Is this a "real" commit?
-      bool commit_low:1;                // see MYSQL_BIN_LOG::ordered_commit
+      bool enabled;                   // see ha_enable_transaction()
+      bool pending;                   // Is the transaction commit pending?
+      bool xid_written;               // The session wrote an XID
+      bool real_commit;               // Is this a "real" commit?
+      bool commit_low;                // see MYSQL_BIN_LOG::ordered_commit
+      bool run_hooks;                 // Call the after_commit hook
-      bool ready_preempt:1;             // internal in MYSQL_BIN_LOG::ordered_commit
+      bool ready_preempt;             // internal in MYSQL_BIN_LOG::ordered_commit
+      MEM_ROOT *log_file_mem_root= &main_mem_root;
+      if (!m_trans_fixed_log_file)
+        m_trans_fixed_log_file= new (log_file_mem_root) char[FN_REFLEN + 1];
+      m_trans_fixed_log_file= strdup_root(log_file_mem_root,
+                                          file + dirname_length(file));
+    {
+      m_trans_fixed_log_file= NULL;
+    }
-    DBUG_PRINT("return", ("m_trans_log_file: %s, m_trans_end_pos: %llu",
-                          m_trans_log_file, m_trans_end_pos));
+    DBUG_PRINT("return", ("m_trans_log_file: %s, m_trans_fixed_log_file: %s, "
+                          "m_trans_end_pos: %llu", m_trans_log_file,
+                          m_trans_fixed_log_file, m_trans_end_pos));
+
+  void get_trans_fixed_pos(const char **file_var, my_off_t *pos_var) const
+  {
+    DBUG_ENTER("THD::get_trans_fixed_pos");
+    if (file_var)
+      *file_var = m_trans_fixed_log_file;
+    if (pos_var)
+      *pos_var= m_trans_end_pos;
+    DBUG_PRINT("return", ("file: %s, pos: %llu",
+                          file_var ? *file_var : "<none>",
+                          pos_var ? *pos_var : 0));
+    DBUG_VOID_RETURN;
+  }
-  int commit_error;
+  enum Commit_error
+  {
+    CE_NONE= 0,
+    CE_FLUSH_ERROR,
... (truncated)
```

### File: `sql/sql_parse.cc`

**Changed lines:**
```diff
-  thd->commit_error= 0;
+  thd->m_trans_fixed_log_file= NULL;
+  thd->commit_error= THD::CE_NONE;
```
