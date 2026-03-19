# Patch Context: MYSQL-GH-d6be2f8d23b1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d6be2f8d23b1fe41f10c7147957faf68b117abb2

### Commit Message
```
[PATCH] BUG#35068461 mysql crashes after detecting DEADLOCK

Related:
Bug 109861 mysql crashes after detecting DEADLOCK

Problem
=======

Under load, the server can report a deadlock in innodb,
and exit.

Root cause
==========

Several conditions are required.

1)

The server is under heavy load.

2)

Some applications queries do acquire a lot of data locks in innodb.

3)

One monitoring query executes:
  SELECT * FROM performance_schema.data_locks;

4)

When executing a scan in innodb,
to report rows to populate the performance_schema.data_locks table,
a lot of rows can be reported at once,
causing a lot of memory consumption.

The number of rows reported at once depends on how many locks can
be taken by a single session, see 2)

5)

Because a possibly unbounded number of rows are returned,
the server may allocate un unbounded amounts of memory,
eventually leading to an out of memory exception.

6)

In the implementation for table performance_schema.data_locks,
a C++ try-catch block handles the exception, and cause the SELECT
to fail with an error instead.

7)

From this point, the server is in an incoherent state,
and will soon fail detecting a deadlock.

The root cause is that the try-catch block on 6) can happen
inside a mutex lock - mutex unlock critical section inside innodb,
leaving the critical section with a mutex still on hold.

Fix
===

After careful analysis, it is determined that the try-catch code
was a bad idea, and causes more issues that it attempts to solve,
because the server code in general is not prepared to handle
C++ exceptions.

This try-catch is removed.

Should out of memory conditions still occur, the server will fail
immediately, instead of failing anyway with a deadlock,
so this removal is not a regression.

Note that, independently of this fix,
the memory consumption for table performance_schema.data_locks
has been reduced, which makes the failure less likely.

See related:
Bug 35240825 performance_schema.data_locks query increased RAM 
```

### File: `mysql-test/r/bad_alloc.result`

**Changed lines:**
```diff
-CREATE DATABASE IF NOT EXISTS db_28977428;
-USE db_28977428;
-CREATE TABLE child (id int(11) NOT NULL) ENGINE=InnoDB;
-Warnings:
-Warning	1681	Integer display width is deprecated and will be removed in a future release.
-INSERT INTO child (id) values (90), (102), (100), (111), (112), (113), (114), (115), (116), (117), (118), (119), (120);
-SET SESSION DEBUG='+d,simulate_bad_alloc_exception_1';
-SELECT count(*) FROM child WHERE id > 100 FOR UPDATE;
-count(*)
-11
-SELECT count(*) FROM performance_schema.data_locks;
-ERROR HY000: Memory allocation error: while scanning data_locks table in function rnd_next.
-SET SESSION DEBUG='-d,simulate_bad_alloc_exception_1';
-SET SESSION DEBUG='+d,simulate_bad_alloc_exception_2';
-SELECT count(*) FROM child WHERE id > 100 FOR UPDATE;
-count(*)
-11
-SELECT count(*) FROM performance_schema.data_lock_waits;
-ERROR HY000: Memory allocation error: while scanning data_lock_waits table in function rnd_next.
-DROP DATABASE db_28977428;
```

### File: `mysql-test/t/bad_alloc.test`

**Changed lines:**
```diff
-# === Purpose ===
-# The std::bad_alloc() exception can be thrown on failure to allocate
-# memory while adding rows to the performance_schema.data_locks table.
-# This test case verifies that the exception is handled properly and
-# an appropriate error is thrown.
-#
-# === Related bugs ===
-# Bug#28977428 - TERMINATE CALLED AFTER THROWING AN INSTANCE OF 'STD::BAD_ALLOC'
-#
-
-CREATE DATABASE IF NOT EXISTS db_28977428;
-USE db_28977428;
-CREATE TABLE child (id int(11) NOT NULL) ENGINE=InnoDB;
-INSERT INTO child (id) values (90), (102), (100), (111), (112), (113), (114), (115), (116), (117), (118), (119), (120);
-#Simulate bad_alloc exception for performance_schema.data_locks table.
-SET SESSION DEBUG='+d,simulate_bad_alloc_exception_1';
-SELECT count(*) FROM child WHERE id > 100 FOR UPDATE;
-SELECT count(*) FROM performance_schema.data_locks;
-SET SESSION DEBUG='-d,simulate_bad_alloc_exception_1';
-#Simulate bad_alloc exception for performance_schema.data_lock_waits table.
-SET SESSION DEBUG='+d,simulate_bad_alloc_exception_2';
-SELECT count(*) FROM child WHERE id > 100 FOR UPDATE;
-SELECT count(*) FROM performance_schema.data_lock_waits;
-
-#Cleanup
-DROP DATABASE db_28977428;
```

### File: `storage/perfschema/table_data_lock_waits.cc`

**Changed lines:**
```diff
-        PSI_engine_data_lock_iterator::scan() can return an unbounded number
-        of rows during a scan, depending on the application payload, as some
-        user sessions may have an unbounded number or records locked.
-        This can cause severe memory spike, which in turn can take the server
-        down if not handled properly. Here a select on the table
-        performance_schema.data_lock_waits will fail with an error, instead of
-        taking the server down, if out of memory conditions occur.
-
-        This is a fail safe only, the implementation of
-        PSI_engine_data_lock_iterator::scan() in each storage engine
-        should be constrained to return fewer rows at a time if necessary,
-        by making more calls to scan(), to handle the load gracefully.
+        The implementation of PSI_engine_data_lock_wait_iterator::scan(),
+        inside a storage engine, is expected to:
+        - (1) not report all the data at once,
+        - (2) implement re-startable scans internally,
+        - (3) report a bounded number of rows per scan.
+
+        This is to allow allocating only a bounded amount of memory
+        in the data container, to cap the peak memory consumption
+        of the container.
+
+        TODO: Innodb_data_lock_wait_iterator::scan()
+        does not satisfy (3) currently.
-      try {
-        DBUG_EXECUTE_IF("simulate_bad_alloc_exception_2",
-                        throw std::bad_alloc(););
-        iterator_done = it->scan(&m_container);
-      } catch (const std::bad_alloc &) {
-        my_error(ER_STD_BAD_ALLOC_ERROR, MYF(0),
-                 "while scanning data_lock_waits table", "rnd_next");
-        return ER_STD_BAD_ALLOC_ERROR;
-      }
+      iterator_done = it->scan(&m_container);
```

### File: `storage/perfschema/table_data_locks.cc`

**Changed lines:**
```diff
-        PSI_engine_data_lock_iterator::scan() can return an unbounded number
-        of rows during a scan, depending on the application payload, as some
-        user sessions may have an unbounded number or records locked.
-        This can cause severe memory spike, which in turn can take the server
-        down if not handled properly. Here a select on the table
-        performance_schema.data_locks will fail with an error, instead of
-        taking the server down, if out of memory conditions occur.
-
-        This is a fail safe only, the implementation of
-        PSI_engine_data_lock_iterator::scan() in each storage engine
-        should be constrained to return fewer rows at a time if necessary,
-        by making more calls to scan(), to handle the load gracefully.
+        The implementation of PSI_engine_data_lock_iterator::scan(),
+        inside a storage engine, is expected to:
+        - (1) not report all the data at once,
+        - (2) implement re-startable scans internally,
+        - (3) report a bounded number of rows per scan (1).
+
+        This is to allow allocating only a bounded amount of memory
+        in the data container, to cap the peak memory consumption
+        of the container.
+
+        TODO: Innodb_data_lock_iterator::scan()
+        does not satisfy (3) currently.
-      try {
-        DBUG_EXECUTE_IF("simulate_bad_alloc_exception_1",
-                        throw std::bad_alloc(););
-        iterator_done = it->scan(&m_container, true);
-      } catch (const std::bad_alloc &) {
-        my_error(ER_STD_BAD_ALLOC_ERROR, MYF(0),
-                 "while scanning data_locks table", "rnd_next");
-        return ER_STD_BAD_ALLOC_ERROR;
-      }
+      iterator_done = it->scan(&m_container, true);
```
