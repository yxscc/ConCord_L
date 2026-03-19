# Patch Context: MYSQL-GH-6aeb0fcbe50f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6aeb0fcbe50f289892188ad2b9a09f3fbe70ab8a

### Commit Message
```
[PATCH] Bug#14100495 VALGRIND: INVALID READ OF SIZE 4 IN
 CLOSECON_HANDLERTON AND THD_HA_DATA

Disconnect THD from global resources (handlers etc.) before
signalling that the thread is done.
This is done to avoid possible race conditions during shutdown of the server.
---
 include/mysql/thread_pool_priv.h |  4 ++--
 libmysqld/lib_sql.cc             |  1 +
 sql/event_scheduler.cc           | 15 ++++++++++-----
 sql/mysqld.cc                    | 20 ++++++++++----------
 sql/mysqld.h                     | 14 ++------------
 sql/rpl_slave.cc                 | 12 +++++++++---
 sql/scheduler.cc                 |  2 +-
 sql/sql_class.cc                 | 30 ++++++++++++++++++++++++------
 sql/sql_class.h                  | 28 +++++++++++++++++++++++++---
 sql/sql_insert.cc                |  1 +
 sql/sql_parse.cc                 |  7 +++----
 11 files changed, 88 insertions(+), 46 deletions(-)
```

### File: `include/mysql/thread_pool_priv.h`

**Changed lines:**
```diff
-/* Cleanup the THD object */
-void thd_cleanup(THD *thd);
+/* Release resources of the THD object */
+void thd_release_resources(THD *thd);
```

### File: `libmysqld/lib_sql.cc`

**Changed lines:**
```diff
+  thd->release_resources();
```

### File: `sql/event_scheduler.cc`

**Changed lines:**
```diff
-    thd->cleanup();
+  inc_thread_running();
-  inc_thread_running();
+
+  dec_thread_running();
+  thd->release_resources();
-  dec_thread_running();
+
+    dec_thread_running();
+    new_thd->release_resources();
-    dec_thread_running();
+
+    dec_thread_running();
+    new_thd->release_resources();
-    dec_thread_running();
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-int32 thread_running;
+int32 num_thread_running;
+  DBUG_ASSERT(thd->release_resources_done());
-  Cleanup THD object
+  Rlease resources of the THD, prior to destruction.
-    thd_cleanup()
+    thd_release_resources()
-void thd_cleanup(THD *thd)
+void thd_release_resources(THD *thd)
-  thd->cleanup();
+  thd->release_resources();
-  thd->cleanup();
+  thd->release_resources();
-    add_global_thread(thd);
-      remove_global_thread(thd);
+    add_global_thread(thd);
-  {"Threads_running",          (char*) &thread_running,         SHOW_INT},
+  {"Threads_running",          (char*) &num_thread_running,     SHOW_INT},
-  global_thread_count= thread_running= kill_blocked_pthreads_flag= wake_pthread=0;
+  global_thread_count= num_thread_running= kill_blocked_pthreads_flag= wake_pthread=0;
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-  num_thread_running= my_atomic_add32(&thread_running, 1);
+  num_thread_running= my_atomic_add32(&num_thread_running, 1);
-  num_thread_running= my_atomic_add32(&thread_running, -1);
+  num_thread_running= my_atomic_add32(&num_thread_running, -1);
-inline int32
-get_thread_running()
-{
-  int32 num_thread_running;
-  my_atomic_rwlock_wrlock(&thread_running_lock);
-  num_thread_running= my_atomic_load32(&thread_running);
-  my_atomic_rwlock_wrunlock(&thread_running_lock);
-  return num_thread_running;
-}
-
```

### File: `sql/rpl_slave.cc`

**Changed lines:**
```diff
-    thd->cleanup();
+
+  thd->release_resources();
+
-    mysql_mutex_lock(&LOCK_thread_count);
-    THD_CHECK_SENTRY(thd);
+    thd->release_resources();
+
+    mysql_mutex_lock(&LOCK_thread_count);
+    THD_CHECK_SENTRY(thd);
+
+  thd->release_resources();
```

### File: `sql/scheduler.cc`

**Changed lines:**
```diff
-  thd_cleanup(thd);
+  thd_release_resources(thd);
```

### File: `sql/sql_class.cc`

**Changed lines:**
```diff
+  m_release_resources_done= false;
-/* Do operations that may take a long time */
-
+/*
+  Do what's needed when one invokes change user.
+  Also used during THD::release_resources, i.e. prior to THD destruction.
+*/
-THD::~THD()
+/**
+  Release most resources, prior to THD destruction.
+ */
+void THD::release_resources()
-  THD_CHECK_SENTRY(this);
-  DBUG_ENTER("~THD()");
-  DBUG_PRINT("info", ("THD dtor, this %p", this));
+  DBUG_ASSERT(m_release_resources_done == false);
+  m_release_resources_done= true;
+}
+
+
+THD::~THD()
+{
+  mysql_mutex_assert_not_owner(&LOCK_thread_count);
+  THD_CHECK_SENTRY(this);
+  DBUG_ENTER("~THD()");
+  DBUG_PRINT("info", ("THD dtor, this %p", this));
+
+  if (!m_release_resources_done)
+    release_resources();
+
```

### File: `sql/sql_class.h`

**Changed lines:**
```diff
-  bool       bootstrap, cleanup_done;
-  
+  bool       bootstrap;
+
+
+  /*
+    The THD dtor is effectively split in two:
+      THD::release_resources() and ~THD().
+
+    We want to minimize the time we hold LOCK_thread_count,
+    so when destroying a global thread, do:
+
+    thd->release_resources()
+    mysql_mutex_lock(&LOCK_thread_count);
+    remove_global_thread(thd);
+    mysql_mutex_unlock(&LOCK_thread_count);
+    delete thd;
+   */
+  void release_resources();
+  bool release_resources_done() const { return m_release_resources_done; }
+
+private:
+  bool m_release_resources_done;
+  bool cleanup_done;
+  void cleanup(void);
+
+public:
-  void cleanup(void);
```

### File: `sql/sql_insert.cc`

**Changed lines:**
```diff
+    thd.release_resources();
```

### File: `sql/sql_parse.cc`

**Changed lines:**
```diff
-  thd->cleanup();
+  thd->release_resources();
-    We need to delete the thd before signalling that bootstrap is done.
-    The reason is that we have to call ha_close_connection(thd)
-    before shutting down InnoDB (this is done by THD::~THD())
+    For safety we delete the thd before signalling that bootstrap is done,
+    since the server will be taken down immediately.
```
