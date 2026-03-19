# Patch Context: MYSQL-GH-cb8c55d7d243

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/cb8c55d7d243bd26f8b1000b6a75cbf5d83a6b50

### Commit Message
```
[PATCH] Bug#24510948: ALTER TABLE+INSERT+DROP DB HANG

Problem: Running insert, alter and drop schema concurrently could
trigger a deadlock.

Root cause was that it was possible to block waiting for a TABLE_SHARE
being opened by another thread while already holding MDL on the
schema. The other thread would, as part of opening the share, attempt
to also acquire MDL on the schema. This could result in a pseudo
deadlock, as the operation would proceed only after the thread
requesting the MDL had timed out.

Solution: When the share is not found in the tdc and there is no prior
MDL on schema, get_table_share() must temporarily release LOCK_open,
acquire MDL on schema, and retry the tdc lookup. This way there is no
need to acquire schema MDL while share->open_in_progress is true. Note
that the MDL now has transaction duration rather than a (shorter) explicit
duration. This should not harm concurrency, as exclusive access to the
schema was always prevented by MDL on a table in it, and concurrent
access is still possible.

(cherry picked from commit 6a87de7a33ba3b9504d9aa6f283701595aa2c1c7)
---
 mysql-test/r/schema.result                    | 27 +++++++++
 mysql-test/suite/perfschema/r/mdl_func.result | 14 +++++
 mysql-test/t/drop.test                        |  2 +-
 mysql-test/t/schema.test                      | 60 ++++++++++++++++++-
 sql/dd/dd_schema.cc                           | 60 ++++++++++++-------
 sql/dd/dd_schema.h                            | 15 +++++
 sql/sql_base.cc                               | 26 ++++++--
 7 files changed, 174 insertions(+), 30 deletions(-)
```

### File: `mysql-test/r/schema.result`

**Changed lines:**
```diff
+#
+# Bug#24510948: ALTER TABLE+INSERT+DROP DB HANG
+#
+CREATE DATABASE db1;
+CREATE TABLE db1.t1(id INT, title VARCHAR(100),
+FULLTEXT fidx(title), PRIMARY KEY(id));
+# Con1 will attempt insert and block holding open_in_progress on share
+SET DEBUG_SYNC= 'get_share_before_open SIGNAL wait_share WAIT_FOR continue_insert';
+SET SESSION lock_wait_timeout= 5;
+INSERT INTO db1.t1 VALUES(1, 'mysql database');
+# Con2 will attempt alter and block before waiting on COND_open
+SET DEBUG_SYNC= 'now WAIT_FOR wait_share';
+SET DEBUG_SYNC= 'get_share_before_COND_open_wait SIGNAL wait_cond WAIT_FOR continue_alter';
+ALTER TABLE db1.t1 DROP INDEX fidx;
+# Con3 will wait until the other connections are waiting for signals,
+# then attempt to drop schema, which requires X-MDL
+SET DEBUG_SYNC= 'now WAIT_FOR wait_cond';
+DROP DATABASE db1;
+# Con3 is now waiting for MDL on schema. Waking the other connections
+# should let them continue (before fix con1 and con2 would deadlock
+# on schema MDL and LOCK_open (protecting share->open_in_progress)
+# until con1 aborts with lock timeout
+SET DEBUG_SYNC= 'now SIGNAL continue_insert';
+SET DEBUG_SYNC= 'now SIGNAL continue_alter';
+# Reaping connection con1
+# Reaping connection con2
+# Reaping connection con3
```

### File: `mysql-test/suite/perfschema/r/mdl_func.result`

**Changed lines:**
```diff
+OBJECT_TYPE	SCHEMA
+OBJECT_SCHEMA	test
+OBJECT_NAME	NULL
+LOCK_TYPE	INTENTION_EXCLUSIVE
+LOCK_DURATION	TRANSACTION
+LOCK_STATUS	GRANTED
+OWNER_THREAD_ID	USER1
+OWNER_THREAD_ID	USER1
+OBJECT_TYPE	SCHEMA
+OBJECT_SCHEMA	test
+OBJECT_NAME	NULL
+LOCK_TYPE	INTENTION_EXCLUSIVE
+LOCK_DURATION	TRANSACTION
+LOCK_STATUS	GRANTED
```

### File: `mysql-test/t/drop.test`

**Changed lines:**
```diff
-  WHERE state = "Waiting for table metadata lock" AND
+  WHERE state = "Waiting for schema metadata lock" AND
```

### File: `mysql-test/t/schema.test`

**Changed lines:**
```diff
-                     WHERE state= 'Waiting for table metadata lock' 
+                     WHERE state= 'Waiting for schema metadata lock'
+
-  WHERE state='Waiting for table metadata lock' and info='DROP DATABASE db1';
+  WHERE state='Waiting for schema metadata lock' and info='DROP DATABASE db1';
+
+
+
+--echo #
+--echo # Bug#24510948: ALTER TABLE+INSERT+DROP DB HANG
+--echo #
+
+CREATE DATABASE db1;
+CREATE TABLE db1.t1(id INT, title VARCHAR(100),
+                    FULLTEXT fidx(title), PRIMARY KEY(id));
+
+--echo # Con1 will attempt insert and block holding open_in_progress on share
+--connect(con1, localhost, root)
+SET DEBUG_SYNC= 'get_share_before_open SIGNAL wait_share WAIT_FOR continue_insert';
+SET SESSION lock_wait_timeout= 5;
+--send INSERT INTO db1.t1 VALUES(1, 'mysql database')
+
+--echo # Con2 will attempt alter and block before waiting on COND_open
+--connect(con2, localhost, root)
+SET DEBUG_SYNC= 'now WAIT_FOR wait_share';
+SET DEBUG_SYNC= 'get_share_before_COND_open_wait SIGNAL wait_cond WAIT_FOR continue_alter';
+--send ALTER TABLE db1.t1 DROP INDEX fidx
+
+--echo # Con3 will wait until the other connections are waiting for signals,
+--echo # then attempt to drop schema, which requires X-MDL
+--connect(con3, localhost, root)
+SET DEBUG_SYNC= 'now WAIT_FOR wait_cond';
+
+--send DROP DATABASE db1
+
+--connection default
+let $wait_condition=
+  SELECT COUNT(*) = 1 FROM information_schema.processlist
+  WHERE state = "Waiting for schema metadata lock" AND
+        info = "DROP DATABASE db1";
+--source include/wait_condition.inc
+
+--echo # Con3 is now waiting for MDL on schema. Waking the other connections
+--echo # should let them continue (before fix con1 and con2 would deadlock
+--echo # on schema MDL and LOCK_open (protecting share->open_in_progress)
+--echo # until con1 aborts with lock timeout
+SET DEBUG_SYNC= 'now SIGNAL continue_insert';
+SET DEBUG_SYNC= 'now SIGNAL continue_alter';
+
+--echo # Reaping connection con1
... (truncated)
```

### File: `sql/dd/dd_schema.cc`

**Changed lines:**
```diff
-bool Schema_MDL_locker::ensure_locked(const char* schema_name)
+bool mdl_lock_schema(THD *thd, const char *schema_name,
+                     enum_mdl_duration duration, MDL_ticket **ticket)
-  // Make sure we have at least an IX lock on the schema name.
-  // Acquire a lock unless we already have it.
+  /*
+    Make sure we have at least an IX lock on the schema name.
+    Acquire a lock unless we already have it.
+  */
-  if (!m_thd->mdl_context.owns_equal_or_stronger_lock(MDL_key::SCHEMA,
-                                                      converted_name, "",
-                                                      MDL_INTENTION_EXCLUSIVE))
+  if (thd->mdl_context.owns_equal_or_stronger_lock(MDL_key::SCHEMA,
+                                                   converted_name, "",
+                                                   MDL_INTENTION_EXCLUSIVE))
+  {
+    return false;
+  }
+
+  // Create a request for an IX_lock on the converted schema name.
+  MDL_request mdl_request;
+  MDL_REQUEST_INIT(&mdl_request, MDL_key::SCHEMA,
+                   converted_name, "",
+                   MDL_INTENTION_EXCLUSIVE,
+                   duration);
+
+  /*
+    Acquire the lock request created above, and check if
+    acquisition fails (e.g. timeout or deadlock).
+  */
+  if (thd->mdl_context.acquire_lock(&mdl_request,
+                                    thd->variables.lock_wait_timeout))
+  {
+    DBUG_ASSERT(thd->is_system_thread() || thd->killed || thd->is_error());
+    return true;
+  }
+  if (ticket != nullptr)
-    // Create a request for an IX_lock with explicit duration
-    // on the converted schema name.
-    MDL_request mdl_request;
-    MDL_REQUEST_INIT(&mdl_request, MDL_key::SCHEMA,
-                     converted_name, "",
-                     MDL_INTENTION_EXCLUSIVE,
-                     MDL_EXPLICIT);
-
-    // Acquire the lock request created above, and check if
-    // acquisition fails (e.g. timeout or deadlock).
-    if (m_thd->mdl_context.acquire_lock(&mdl_request,
-                                        m_thd->variables.lock_wait_timeout))
-    {
... (truncated)
```

### File: `sql/dd/dd_schema.h`

**Changed lines:**
```diff
+#include "sql/mdl.h"    // enum_mdl_duration
+
+
+/**
+  Acquire MDL on schema name.
+  @param         thd         Thread context.
+  @param         schema_name Schema to check for.
+  @param         duration    duration type for MDL
+  @param[OUT]    ticket where to store ticket pointer
+  (default: nullptr, no ticket pointer will be stored)
+  @return        false if success, true if error.
+*/
+bool mdl_lock_schema(THD *thd, const char *schema_name,
+                     enum_mdl_duration duration, MDL_ticket **ticket= nullptr);
+
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
-    if (it == table_def_cache->end()) break;
+    if (it == table_def_cache->end())
+    {
+      if (thd->mdl_context.owns_equal_or_stronger_lock(MDL_key::SCHEMA,
+                                                       db, "",
+                                                       MDL_INTENTION_EXCLUSIVE))
+      {
+         break;
+      }
+      mysql_mutex_unlock(&LOCK_open);
+
+      if (dd::mdl_lock_schema(thd, db, MDL_TRANSACTION))
+      {
+        // Lock LOCK_open again to preserve function contract
+        mysql_mutex_lock(&LOCK_open);
+        DBUG_RETURN(nullptr);
+      }
+      mysql_mutex_lock(&LOCK_open);
+      // Need to re-try the find after getting the mutex again
+      continue;
+    }
+    DEBUG_SYNC(thd, "get_share_before_COND_open_wait");
-    dd::Schema_MDL_locker mdl_handler(thd);
-    if (mdl_handler.ensure_locked(share->db.str) ||
-        thd->dd_client()->acquire(share->db.str, &sch) ||
+    if (thd->dd_client()->acquire(share->db.str, &sch) ||
```
