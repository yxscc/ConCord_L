# Patch Context: MYSQL-GH-3f29aff167aa

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3f29aff167aabed46b3e5901fb56e01a68e214b1

### Commit Message
```
[PATCH] ndb - implemented mutex deadlock detector ala linux kernel
 lockdep   (google linux kernel lockdep dor description)   1) currently only
 active if setting NDB_EXTRA_FLAGS=-DNDB_MUTEX_DEADLOCK_DETECTOR   2) only
 "monitors" NdbMutex (e.g not mysql mutexes)   3) only supports basic/simple
 schemes...i.e not nested locking etc..      (but we don't use that anyway)

  Found the ndb_mgmd mutex deadlock directly
  When a potential deadlock is detected, code aborts
---
 storage/ndb/include/portlib/NdbMutex.h        |   7 +-
 storage/ndb/src/common/portlib/CMakeLists.txt |   2 +-
 storage/ndb/src/common/portlib/Makefile.am    |   3 +-
 storage/ndb/src/common/portlib/NdbCondition.c |   8 +-
 storage/ndb/src/common/portlib/NdbMutex.c     |  69 ++-
 .../portlib/NdbMutex_DeadlockDetector.cpp     | 422 ++++++++++++++++++
 .../portlib/NdbMutex_DeadlockDetector.h       |  73 +++
 storage/ndb/src/common/portlib/NdbThread.c    |  41 +-
 storage/ndb/src/common/util/ndb_init.cpp      |   7 +-
 9 files changed, 619 insertions(+), 13 deletions(-)
 create mode 100644 storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.cpp
 create mode 100644 storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.h
```

### File: `storage/ndb/include/portlib/NdbMutex.h`

**Changed lines:**
```diff
-#ifndef NDB_MUTEX_STAT
+#if !defined NDB_MUTEX_STAT && !defined NDB_MUTEX_DEADLOCK_DETECTOR
+#ifdef NDB_MUTEX_STAT
+#endif
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  struct ndb_mutex_state * m_mutex_state;
+#endif
```

### File: `storage/ndb/src/common/portlib/CMakeLists.txt`

**Changed lines:**
```diff
-            NdbNuma.cpp)
+            NdbNuma.cpp NdbMutex_DeadlockDetector.cpp)
```

### File: `storage/ndb/src/common/portlib/Makefile.am`

**Changed lines:**
```diff
-	NdbConfig.c NdbDir.cpp ndb_socket.cpp
+	NdbConfig.c NdbDir.cpp ndb_socket.cpp \
+        NdbMutex_DeadlockDetector.cpp
```

### File: `storage/ndb/src/common/portlib/NdbCondition.c`

**Changed lines:**
```diff
+#if defined NDB_MUTEX_STAT || defined NDB_MUTEX_DEADLOCK_DETECTOR
+#define NDB_MUTEX_STRUCT
+#endif
+
-#ifdef NDB_MUTEX_STAT
+#ifdef NDB_MUTEX_STRUCT
-#ifdef NDB_MUTEX_STAT
+#ifdef NDB_MUTEX_STRUCT
```

### File: `storage/ndb/src/common/portlib/NdbMutex.c`

**Changed lines:**
```diff
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+#include "NdbMutex_DeadlockDetector.h"
+#endif
+
+#if defined NDB_MUTEX_STAT || defined NDB_MUTEX_DEADLOCK_DETECTOR
+#define NDB_MUTEX_STRUCT
+#endif
+
+void
+NdbMutex_SysInit()
+{
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  NdbMutex_DeadlockDetectorInit();
+#endif
+}
+
+void
+NdbMutex_SysEnd()
+{
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  NdbMutex_DeadlockDetectorEnd();
+#endif
+}
+
+  (void)name;
-#ifdef NDB_MUTEX_STAT
+#ifdef NDB_MUTEX_STRUCT
+  p = &pNdbMutex->mutex;
+
+#ifdef NDB_MUTEX_STAT
-  p = &pNdbMutex->mutex;
+#endif
+
-  (void)name;
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  if (result == 0)
+  {
+    ndb_mutex_created(pNdbMutex);
+  }
+#endif
-#ifdef NDB_MUTEX_STAT
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  ndb_mutex_destoyed(p_mutex);
+#endif
+
+#ifdef NDB_MUTEX_STRUCT
+#elif defined NDB_MUTEX_STRUCT
+  result = pthread_mutex_lock(&p_mutex->mutex);
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
... (truncated)
```

### File: `storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.cpp`

**Changed lines:**
```diff
+/*
+   Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License as published by
+   the Free Software Foundation; version 2 of the License.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA
+*/
+
+#include <NdbMutex.h>
+#include <NdbThread.h>
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+
+#include "NdbMutex_DeadlockDetector.h"
+
+#define NDB_THREAD_TLS_SELF NDB_THREAD_TLS_MAX
+
+static NdbMutex g_mutex_no_mutex; // We need a mutex to assign numbers to mutexes...
+static nmdd_mask g_mutex_no_mask = { 0, 0 };
+
+static unsigned alloc_mutex_no();
+static void release_mutex_no(unsigned no);
+
+static NdbMutex* get_element(struct nmdd_mutex_array *, unsigned i);
+static void add_mutex_to_array(struct nmdd_mutex_array *, NdbMutex*);
+static void remove_mutex_from_array(struct nmdd_mutex_array *, NdbMutex*);
+
+static void set_bit(struct nmdd_mask *, unsigned no);
+static void clear_bit(struct nmdd_mask* , unsigned no);
+static bool check_bit(const struct nmdd_mask* , unsigned no);
+
+static void release(struct nmdd_mutex_array *);
+static void release(struct nmdd_mask*);
+
+extern "C"
+void
+NdbMutex_DeadlockDetectorInit()
+{
+  NdbMutex_Init(&g_mutex_no_mutex);
+}
+
+extern "C"
... (truncated)
```

### File: `storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.h`

**Changed lines:**
```diff
+/*
+   Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License as published by
+   the Free Software Foundation; version 2 of the License.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA
+*/
+
+#ifndef NDB_MUTEX_DEADLOCK_DETECTOR_H
+#define NDB_MUTEX_DEADLOCK_DETECTOR_H
+
+#include <NdbMutex.h>
+
+struct nmdd_mask
+{
+  unsigned char * m_mask;
+  unsigned m_len;
+};
+
+struct nmdd_mutex_array
+{
+  NdbMutex ** m_array;
+  unsigned m_used;
+  unsigned m_array_len;
+};
+
+struct ndb_mutex_state
+{
+  struct nmdd_mask m_locked_before_mask; /* mutexes held when locking this mutex */
+  struct nmdd_mutex_array m_locked_before_list; /* mutexes held when locking this mutex */
+
+  struct nmdd_mutex_array m_locked_after_list; /* mutexes locked when holding this mutex*/
+  struct nmdd_mask m_locked_after_mask;        /* mask (for quick check) */
+
+  unsigned m_no; /* my mutex "id" (for access in masks) */
+};
+
+struct ndb_mutex_thr_state
+{
+  struct nmdd_mutex_array m_mutexes_locked;
+};
... (truncated)
```

### File: `storage/ndb/src/common/portlib/NdbThread.c`

**Changed lines:**
```diff
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+#include "NdbMutex_DeadlockDetector.h"
+#endif
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  struct ndb_mutex_thr_state m_mutex_thr_state;
+#endif
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+      ndb_mutex_thread_init(&ss->m_mutex_thr_state);
+#endif
+
+static struct NdbThread* g_main_thread = 0;
+  if (g_main_thread != 0)
+  {
+    if (name)
+    {
+      strnmov(g_main_thread->thread_name, name, sizeof(tmpThread->thread_name));
+    }
+    DBUG_RETURN(g_main_thread);
+  }
+
-  return tmpThread;
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  ndb_mutex_thread_init(&tmpThread->m_mutex_thr_state);
+#endif
+
+  g_main_thread = tmpThread;
+  DBUG_RETURN(tmpThread);
-  result = pthread_create(&tmpThread->thread, 
+  result = pthread_create(&tmpThread->thread,
-    return 0;
+    DBUG_RETURN(0);
+#ifndef NDB_MUTEX_DEADLOCK_DETECTOR
+#else
+static pthread_key(void*, tls_keys[NDB_THREAD_TLS_MAX + 1]);
+#endif
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  pthread_key_create(&(tls_keys[NDB_THREAD_TLS_MAX]), NULL);
+#endif
+  NdbThread_CreateObject(0);
```

### File: `storage/ndb/src/common/util/ndb_init.cpp`

**Changed lines:**
```diff
+extern "C" void NdbMutex_SysInit();
+extern "C" void NdbMutex_SysEnd();
+  NdbMutex_SysInit();
-  NdbThread_End();
+
+  NdbThread_End();
+  NdbMutex_SysEnd();
```
