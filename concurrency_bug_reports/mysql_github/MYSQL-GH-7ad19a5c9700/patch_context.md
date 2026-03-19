# Patch Context: MYSQL-GH-7ad19a5c9700

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7ad19a5c9700fb1edcdd3a223999f6ed978a85c4

### Commit Message
```
[PATCH] Bug#22291505: SWITCH FROM MYSYS ATOMICS TO C++11 ATOMICS IN
             CONNECT/DISCONNECT CODE

This patch replaces the usage of my_atomic_* in connect/disconnect
code with C++11 atomics. This simplifies code (no need to remember
to use my_atomic functions every access, not limited to int32/int64).
This also avoid the potential performance issue from the fact that
the my_atomic version of load is really a store.
---
 sql/mysqld_thd_manager.cc           |  4 ++--
 sql/mysqld_thd_manager.h            | 19 ++++++++---------
 unittest/gunit/mysys_my_atomic-t.cc | 33 +++++++++++++++++++++++++++++
 3 files changed, 44 insertions(+), 12 deletions(-)
```

### File: `sql/mysqld_thd_manager.cc`

**Changed lines:**
```diff
-    num_thread_running(0),
-    thread_created(0),
+    atomic_num_thread_running(0),
+    atomic_thread_created(0),
```

### File: `sql/mysqld_thd_manager.h`

**Changed lines:**
```diff
-#include "my_atomic.h"         // my_atomic_add32
+#include <atomic>
+
-    @note       This is a dirty read.
-  int get_num_thread_running() const { return num_thread_running; }
+  int get_num_thread_running() const { return atomic_num_thread_running; }
-    my_atomic_add32(&num_thread_running, 1);
+    atomic_num_thread_running++;
-    my_atomic_add32(&num_thread_running, -1);
+    atomic_num_thread_running--;
-    @note             This is a dirty read.
-    return static_cast<ulonglong>(thread_created);
+    return atomic_thread_created;
-    my_atomic_add64(&thread_created, 1);
+    atomic_thread_created++;
-  volatile int32 num_thread_running;
+  std::atomic<int> atomic_num_thread_running;
-  volatile int64 thread_created;
+  std::atomic<ulonglong> atomic_thread_created;
```

### File: `unittest/gunit/mysys_my_atomic-t.cc`

**Changed lines:**
```diff
+#include <atomic>
+
+// A very simple perf test of load/store.
+
+#ifndef DBUG_OFF
+static const int num_iterations= 1; // No point in debug mode
+#else
+static const int num_iterations= 10000; // Should be increased for testing.
+#endif
+
+TEST(Mysys, AtomicPerfMy)
+{
+  volatile int64 a= 0;
+  for (int64 i = 0; i < num_iterations; i++)
+  {
+    int64 v= my_atomic_load64(&a);
+    EXPECT_EQ(v, i);
+    my_atomic_add64(&a, 1);
+  }
+}
+
+
+TEST(Mysys, AtomicPerfStd)
+{
+  std::atomic<int64> a { 0 };
+  for (int64 i = 0; i < num_iterations; i++)
+  {
+    int64 v= a;
+    EXPECT_EQ(v, i);
+    a++;
+  }
+}
+
```
