# Patch Context: MYSQL-GH-d03adb871b30

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d03adb871b309cf0431316f14d16bcfe305a9a8c

### Commit Message
```
[PATCH] Bug#28510721 TSAN: DATA RACE IN EVENT_QUEUE::LOCK_DATA

Fix data race in Event_queue::Lock_data() by making
Event_queue::mutex_last_attempted_lock_at_line
             mutex_last_attempted_lock_in_func
             mutex_queue_data_attempting_lock
atomic variables.

The contents of these variables are printed by the SIGHUP
signal handler and by COM_DEBUG if the events scheduler is
active. Note that since these variables are updated separately,
it is still not guaranteed that they together form a consistent
state.

Change-Id: Ie7719ab78eceb3a6afb0cdd2e959aaccc4a7c1b3
---
 sql/event_queue.cc | 5 +++--
 sql/event_queue.h  | 9 +++++----
 2 files changed, 8 insertions(+), 6 deletions(-)
```

### File: `sql/event_queue.cc`

**Changed lines:**
```diff
-    printf("Last lock attempt at: %s:%u\n", mutex_last_attempted_lock_in_func,
-           mutex_last_attempted_lock_at_line);
+    printf("Last lock attempt at: %s:%u\n",
+           mutex_last_attempted_lock_in_func.load(),
+           mutex_last_attempted_lock_at_line.load());
```

### File: `sql/event_queue.h`

**Changed lines:**
```diff
-/* Copyright (c) 2004, 2017, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2004, 2018, Oracle and/or its affiliates. All rights reserved.
+#include <atomic>
-  uint mutex_last_attempted_lock_at_line;
+  std::atomic<uint> mutex_last_attempted_lock_at_line;
-  const char *mutex_last_attempted_lock_in_func;
+  std::atomic<const char *> mutex_last_attempted_lock_in_func;
-  bool mutex_queue_data_attempting_lock;
+  std::atomic<bool> mutex_queue_data_attempting_lock;
```
