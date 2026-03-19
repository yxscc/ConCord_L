# Patch Context: MYSQL-GH-e58dae001788

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e58dae0017887faea62bc465d2eeb62f20ef18b2

### Commit Message
```
[PATCH] WL#7655: Remove MY_ATOMIC_MODE_RWLOCKS

This patch removes the MY_ATOMIC_MODE_RWLOCKS atomics implementation
based on mutexes. This means that native atomics support is now required.

The patch simplifies our atomics API, by removing all my_atomic_rwlock_* macros
as well as my_atomic_rwlock_t.

The patch also removes the MY_ATOMIC_MODE_RWLOCKS and
WITH_ATOMIC_LOCKS CMake parameters.
---
 cmake/os/WindowsCache.cmake                   |   1 +
 configure.cmake                               |  23 +--
 include/atomic/rwlock.h                       | 122 ------------
 include/lf.h                                  | 173 +++++-------------
 include/my_atomic.h                           |  46 +----
 mysys/lf_alloc-pin.c                          |  48 +++--
 mysys/lf_dynarray.c                           |  12 +-
 mysys/lf_hash.c                               |  74 ++++----
 sql/binlog.cc                                 |  17 --
 sql/binlog.h                                  |  10 +-
 sql/mdl.cc                                    |  52 +-----
 sql/mysqld.cc                                 |   9 -
 sql/mysqld.h                                  |  10 +-
 sql/mysqld_thd_manager.cc                     |  29 ---
 sql/mysqld_thd_manager.h                      |  22 ++-
 sql/rpl_gtid.h                                |  18 +-
 sql/rpl_rli.cc                                |   3 -
 sql/sp_cache.cc                               |  16 +-
 sql/sp_cache.h                                |  20 +-
 sql/sp_head.cc                                |   2 -
 sql/sql_base.cc                               |   2 -
 storage/perfschema/CMakeLists.txt             |   1 -
 storage/perfschema/pfs_atomic.cc              |  78 --------
 storage/perfschema/pfs_atomic.h               | 141 ++------------
 storage/perfschema/pfs_server.cc              |   4 -
 .../perfschema/unittest/pfs_account-oom-t.cc  |   4 -
 storage/perfschema/unittest/pfs_host-oom-t.cc |   4 -
 .../perfschema/unittest/pfs_instr-o
```

### File: `cmake/os/WindowsCache.cmake`

**Changed lines:**
```diff
+SET(HAVE_GCC_ATOMIC_BUILTINS CACHE  INTERNAL "")
```

### File: `configure.cmake`

**Changed lines:**
```diff
-IF(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
-IF(WITH_ATOMIC_OPS STREQUAL "rwlocks")
-  SET(MY_ATOMIC_MODE_RWLOCK 1 CACHE BOOL "Use pthread rwlocks for atomic ops")
-ELSEIF(WITH_ATOMIC_OPS STREQUAL "smp")
-ELSEIF(NOT WITH_ATOMIC_OPS)
-  CHECK_CXX_SOURCE_COMPILES("
+CHECK_CXX_SOURCE_COMPILES("
-  IF(NOT HAVE_GCC_ATOMIC_BUILTINS)
-    MESSAGE(WARNING
-    "Unsupported version of GCC/Clang is used which does not support Atomic "
-    "Builtins. Using pthread rwlocks instead.")
-  ENDIF(NOT HAVE_GCC_ATOMIC_BUILTINS)
-ELSE()
-  MESSAGE(FATAL_ERROR "${WITH_ATOMIC_OPS} is not a valid value for WITH_ATOMIC_OPS!")
-ENDIF()
-ENDIF()
-
-SET(WITH_ATOMIC_LOCKS "${WITH_ATOMIC_LOCKS}" CACHE STRING
-"Implement atomic operations using pthread rwlocks or atomic CPU
-instructions for multi-processor or uniprocessor
-configuration. By default gcc built-in sync functions are used,
-if available and 'smp' configuration otherwise.")
-MARK_AS_ADVANCED(WITH_ATOMIC_LOCKS MY_ATOMIC_MODE_RWLOCK)
```

### File: `include/atomic/rwlock.h`

**Changed lines:**
```diff
-#ifndef ATOMIC_RWLOCK_INCLUDED
-#define ATOMIC_RWLOCK_INCLUDED
-
-/* Copyright (c) 2006, 2014, Oracle and/or its affiliates. All rights reserved.
-
-   This program is free software; you can redistribute it and/or modify
-   it under the terms of the GNU General Public License as published by
-   the Free Software Foundation; version 2 of the License.
-
-   This program is distributed in the hope that it will be useful,
-   but WITHOUT ANY WARRANTY; without even the implied warranty of
-   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
-   GNU General Public License for more details.
-
-   You should have received a copy of the GNU General Public License
-   along with this program; if not, write to the Free Software
-   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
-
-#include "my_pthread.h"
-
-typedef struct {pthread_mutex_t rw;} my_atomic_rwlock_t;
-
-/*
-  we're using read-write lock macros but map them to mutex locks, and they're
-  faster. Still, having semantically rich API we can change the
-  underlying implementation, if necessary.
-*/
-#define my_atomic_rwlock_destroy(name)     pthread_mutex_destroy(& (name)->rw)
-#define my_atomic_rwlock_init(name)        pthread_mutex_init(& (name)->rw, 0)
-#define my_atomic_rwlock_rdlock(name)      pthread_mutex_lock(& (name)->rw)
-#define my_atomic_rwlock_wrlock(name)      pthread_mutex_lock(& (name)->rw)
-#define my_atomic_rwlock_rdunlock(name)    pthread_mutex_unlock(& (name)->rw)
-#define my_atomic_rwlock_wrunlock(name)    pthread_mutex_unlock(& (name)->rw)
-
-static inline int my_atomic_cas32(int32 volatile *a, int32 *cmp, int32 set)
-{
-  int ret= (*a == *cmp);
-  if (ret)
-    *a= set;
-  else
-    *cmp=*a;
-  return ret;
-}
-
-static inline int my_atomic_cas64(int64 volatile *a, int64 *cmp, int64 set)
-{
-  int ret= (*a == *cmp);
-  if (ret)
-    *a= set;
-  else
... (truncated)
```

### File: `include/lf.h`

**Changed lines:**
```diff
+#include "my_sys.h"
-/*
-  Helpers to define both func() and _func(), where
-  func() is a _func() protected by my_atomic_rwlock_wrlock()
-*/
-
-#define lock_wrap(f, t, proto_args, args, lock) \
-t _ ## f proto_args;                            \
-static inline t f  proto_args                   \
-{                                               \
-  t ret;                                        \
-  my_atomic_rwlock_wrlock(lock);                \
-  ret= _ ## f args;                             \
-  my_atomic_rwlock_wrunlock(lock);              \
-  return ret;                                   \
-}
-
-#define lock_wrap_void(f, proto_args, args, lock) \
-void _ ## f proto_args;                         \
-static inline void f proto_args                 \
-{                                               \
-  my_atomic_rwlock_wrlock(lock);                \
-  _ ## f args;                                  \
-  my_atomic_rwlock_wrunlock(lock);              \
-}
-
-#define nolock_wrap(f, t, proto_args, args)     \
-t _ ## f proto_args;                            \
-static inline t f  proto_args                   \
-{                                               \
-  return _ ## f args;                           \
-}
-
-#define nolock_wrap_void(f, proto_args, args)   \
-void _ ## f proto_args;                         \
-static inline void f proto_args                 \
-{                                               \
-  _ ## f args;                                  \
-}
-
-  my_atomic_rwlock_t lock;
-
-nolock_wrap(lf_dynarray_value, void *,
-            (LF_DYNARRAY *array, uint idx),
-            (array, idx))
-lock_wrap(lf_dynarray_lvalue, void *,
-          (LF_DYNARRAY *array, uint idx),
-          (array, idx),
-          &array->lock)
-nolock_wrap(lf_dynarray_iterate, int,
... (truncated)
```

### File: `include/my_atomic.h`

**Changed lines:**
```diff
-
-  NOTE This operations are not always atomic, so they always must be
-  enclosed in my_atomic_rwlock_rdlock(lock)/my_atomic_rwlock_rdunlock(lock)
-  or my_atomic_rwlock_wrlock(lock)/my_atomic_rwlock_wrunlock(lock).
-  Hint: if a code block makes intensive use of atomic ops, it make sense
-  to take/release rwlock once for the whole block, not for every statement.
-
-  On architectures where these operations are really atomic, rwlocks will
-  be optimized away.
-  Attempt to do atomic ops without locks
-
-  builtins if available, otherwise we fallback to rw locks. If
-  neither Visual C++ or gcc we still choose the Solaris
-  implementation on Solaris (mainly for SunStudio compilers).
+  builtins if available. If neither Visual C++ or gcc we still choose
+  the Solaris implementation on Solaris (mainly for SunStudio compilers).
-#ifndef MY_ATOMIC_MODE_RWLOCKS
-#  if defined(_MSC_VER)
-#    include "atomic/generic-msvc.h"
-#  elif defined(HAVE_SOLARIS_ATOMIC)
-#    include "atomic/solaris.h"
-#  elif defined(HAVE_GCC_ATOMIC_BUILTINS)
-#    include "atomic/gcc_builtins.h"
-#  else
-#    define MY_ATOMIC_MODE_RWLOCKS 1
-#  endif
-#endif /* !MY_ATOMIC_MODE_RWLOCKS */
-
-#ifdef MY_ATOMIC_MODE_RWLOCKS
-#  include "atomic/rwlock.h"
+#if defined(_MSC_VER)
+#  include "atomic/generic-msvc.h"
+#elif defined(HAVE_SOLARIS_ATOMIC)
+#  include "atomic/solaris.h"
+#elif defined(HAVE_GCC_ATOMIC_BUILTINS)
+#  include "atomic/gcc_builtins.h"
-typedef char my_atomic_rwlock_t __attribute__ ((unused));
-#  define my_atomic_rwlock_destroy(name)
-#  define my_atomic_rwlock_init(name)
-#  define my_atomic_rwlock_rdlock(name)
-#  define my_atomic_rwlock_wrlock(name)
-#  define my_atomic_rwlock_rdunlock(name)
-#  define my_atomic_rwlock_wrunlock(name)
-#endif /* MY_ATOMIC_MODE_RWLOCKS */
+#  error Native atomics support not found!
+#endif
```

### File: `mysys/lf_alloc-pin.c`

**Changed lines:**
```diff
-static void _lf_pinbox_real_free(LF_PINS *pins);
+static void lf_pinbox_real_free(LF_PINS *pins);
-  Get pins from a pinbox. Usually called via lf_alloc_get_pins() or
-  lf_hash_get_pins().
+  Get pins from a pinbox.
-LF_PINS *_lf_pinbox_get_pins(LF_PINBOX *pinbox)
+LF_PINS *lf_pinbox_get_pins(LF_PINBOX *pinbox)
-      el= (LF_PINS *)_lf_dynarray_lvalue(&pinbox->pinarray, pins);
+      el= (LF_PINS *)lf_dynarray_lvalue(&pinbox->pinarray, pins);
-    el= (LF_PINS *)_lf_dynarray_value(&pinbox->pinarray, pins);
+    el= (LF_PINS *)lf_dynarray_value(&pinbox->pinarray, pins);
-  Put pins back to a pinbox. Usually called via lf_alloc_put_pins() or
-  lf_hash_put_pins().
+  Put pins back to a pinbox.
-void _lf_pinbox_put_pins(LF_PINS *pins)
+void lf_pinbox_put_pins(LF_PINS *pins)
-    _lf_pinbox_real_free(pins);
+    lf_pinbox_real_free(pins);
-      my_atomic_rwlock_wrunlock(&pins->pinbox->pinarray.lock);
-      my_atomic_rwlock_wrlock(&pins->pinbox->pinarray.lock);
-    add an object to purgatory. if necessary, call _lf_pinbox_real_free()
+    add an object to purgatory. if necessary, call lf_pinbox_real_free()
-void _lf_pinbox_free(LF_PINS *pins, void *addr)
+void lf_pinbox_free(LF_PINS *pins, void *addr)
-    _lf_pinbox_real_free(pins);
+    lf_pinbox_real_free(pins);
-  callback for _lf_dynarray_iterate:
+  callback for lf_dynarray_iterate:
-  callback for _lf_dynarray_iterate:
+  callback for lf_dynarray_iterate:
-static void _lf_pinbox_real_free(LF_PINS *pins)
+static void lf_pinbox_real_free(LF_PINS *pins)
-      _lf_dynarray_iterate(&pinbox->pinarray,
-                           (lf_dynarray_func)harvest_pins, &hv);
+      lf_dynarray_iterate(&pinbox->pinarray,
+                          (lf_dynarray_func)harvest_pins, &hv);
-        if (_lf_dynarray_iterate(&pinbox->pinarray,
-                                 (lf_dynarray_func)match_pins, cur))
+        if (lf_dynarray_iterate(&pinbox->pinarray,
+                                (lf_dynarray_func)match_pins, cur))
-  callback for _lf_pinbox_real_free to free a list of unpinned objects -
+  callback for lf_pinbox_real_free to free a list of unpinned objects -
-void *_lf_alloc_new(LF_PINS *pins)
+void *lf_alloc_new(LF_PINS *pins)
-      _lf_pin(pins, 0, node);
+      lf_pin(pins, 0, node);
-  _lf_unpin(pins, 0);
+  lf_unpin(pins, 0);
```

### File: `mysys/lf_dynarray.c`

**Changed lines:**
```diff
-  my_atomic_rwlock_init(&array->lock);
-  my_atomic_rwlock_destroy(&array->lock);
-void *_lf_dynarray_lvalue(LF_DYNARRAY *array, uint idx)
+void *lf_dynarray_lvalue(LF_DYNARRAY *array, uint idx)
-void *_lf_dynarray_value(LF_DYNARRAY *array, uint idx)
+void *lf_dynarray_value(LF_DYNARRAY *array, uint idx)
-    each. _lf_dynarray_iterate() calls user-supplied function on every array
+    each. lf_dynarray_iterate() calls user-supplied function on every array
-      for (i=0; i < N; i++) { func(_lf_dynarray_value(dynarray, i)); }
+      for (i=0; i < N; i++) { func(lf_dynarray_value(dynarray, i)); }
-int _lf_dynarray_iterate(LF_DYNARRAY *array, lf_dynarray_func func, void *arg)
+int lf_dynarray_iterate(LF_DYNARRAY *array, lf_dynarray_func func, void *arg)
```

### File: `mysys/lf_hash.c`

**Changed lines:**
```diff
-    _lf_pin(pins, 1, cursor->curr);
+    lf_pin(pins, 1, cursor->curr);
-      _lf_pin(pins, 0, cursor->next);
+      lf_pin(pins, 0, cursor->next);
-      _lf_pin(pins, 2, cursor->curr);
+      lf_pin(pins, 2, cursor->curr);
-        _lf_alloc_free(pins, cursor->curr);
+        lf_pinbox_free(pins, cursor->curr);
-    _lf_pin(pins, 1, cursor->curr);
+    lf_pin(pins, 1, cursor->curr);
-    _lf_pin(pins, 1, cursor->curr);
+    lf_pin(pins, 1, cursor->curr);
-      _lf_pin(pins, 0, cursor->next);
+      lf_pin(pins, 0, cursor->next);
-      _lf_pin(pins, 2, cursor->curr);
+      lf_pin(pins, 2, cursor->curr);
-        _lf_alloc_free(pins, cursor->curr);
+        lf_pinbox_free(pins, cursor->curr);
-    _lf_pin(pins, 1, cursor->curr);
+    lf_pin(pins, 1, cursor->curr);
-  _lf_unpin(pins, 0);
-  _lf_unpin(pins, 1);
-  _lf_unpin(pins, 2);
+  lf_unpin(pins, 0);
+  lf_unpin(pins, 1);
+  lf_unpin(pins, 2);
-          _lf_alloc_free(pins, cursor.curr);
+          lf_pinbox_free(pins, cursor.curr);
-  _lf_unpin(pins, 0);
-  _lf_unpin(pins, 1);
-  _lf_unpin(pins, 2);
+  lf_unpin(pins, 0);
+  lf_unpin(pins, 1);
+  lf_unpin(pins, 2);
-    _lf_pin(pins, 2, cursor.curr);
-  _lf_unpin(pins, 0);
-  _lf_unpin(pins, 1);
+    lf_pin(pins, 2, cursor.curr);
+  lf_unpin(pins, 0);
+  lf_unpin(pins, 1);
-  LF_SLIST *el, **head= (LF_SLIST **)_lf_dynarray_value(&hash->array, 0);
+  LF_SLIST *el, **head= (LF_SLIST **)lf_dynarray_value(&hash->array, 0);
-  lf_rwlock_by_pins(pins);
-  node= (LF_SLIST *)_lf_alloc_new(pins);
+  node= (LF_SLIST *)lf_alloc_new(pins);
-  el= _lf_dynarray_lvalue(&hash->array, bucket);
+  el= lf_dynarray_lvalue(&hash->array, bucket);
-    _lf_alloc_free(pins, node);
-    lf_rwunlock_by_pins(pins);
+    lf_pinbox_free(pins, node);
... (truncated)
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
-    my_atomic_rwlock_destroy(&m_prep_xids_lock);
-  my_atomic_rwlock_init(&m_prep_xids_lock);
-  my_atomic_rwlock_rdlock(&opt_binlog_max_flush_queue_time_lock);
-  my_atomic_rwlock_rdunlock(&opt_binlog_max_flush_queue_time_lock);
-  my_atomic_rwlock_init(&m_state_lock);
-  my_atomic_rwlock_wrlock(&m_state_lock);
-  my_atomic_rwlock_wrunlock(&m_state_lock);
-  my_atomic_rwlock_rdlock(&m_state_lock);
-  my_atomic_rwlock_rdunlock(&m_state_lock);
-/**
-  Destructor for Logical clock.
-*/
-Logical_clock::~Logical_clock()
-{
-  my_atomic_rwlock_destroy(&m_state_lock);
-}
-
```

### File: `sql/binlog.h`

**Changed lines:**
```diff
-  my_atomic_rwlock_t m_state_lock;
-  ~Logical_clock();
+  ~Logical_clock() { }
-  my_atomic_rwlock_t m_prep_xids_lock;
-    my_atomic_rwlock_wrlock(&m_prep_xids_lock);
-    my_atomic_rwlock_wrunlock(&m_prep_xids_lock);
-    my_atomic_rwlock_wrlock(&m_prep_xids_lock);
-    my_atomic_rwlock_wrunlock(&m_prep_xids_lock);
-    my_atomic_rwlock_rdlock(&m_prep_xids_lock);
-    my_atomic_rwlock_rdunlock(&m_prep_xids_lock);
```

### File: `sql/mdl.cc`

**Changed lines:**
```diff
-    my_atomic_rwlock_wrlock(&m_unused_lock_objects_lock);
-    my_atomic_rwlock_wrunlock(&m_unused_lock_objects_lock);
-    int32 unused_locks;
-
-    my_atomic_rwlock_wrlock(&m_unused_lock_objects_lock);
-    unused_locks= my_atomic_add32(&m_unused_lock_objects, 1) + 1;
-    my_atomic_rwlock_wrunlock(&m_unused_lock_objects_lock);
+    int32 unused_locks= my_atomic_add32(&m_unused_lock_objects, 1) + 1;
-  /**
-    Lock protecting m_unused_lock_objects counter to be used on systems
-    without native atomics support.
-  */
-  my_atomic_rwlock_t m_unused_lock_objects_lock;
-  my_atomic_rwlock_init(&m_unused_lock_objects_lock);
-  my_atomic_rwlock_destroy(&m_unused_lock_objects_lock);
-
-    my_atomic_rwlock_wrlock(&m_unused_lock_objects_lock);
-    my_atomic_rwlock_wrunlock(&m_unused_lock_objects_lock);
-      my_atomic_rwlock_wrlock(&m_unused_lock_objects_lock);
-      my_atomic_rwlock_wrunlock(&m_unused_lock_objects_lock);
-#ifdef MY_ATOMIC_MODE_RWLOCKS
-/*
-  In cases when platform lacks support for native atomics we rely on
-  MDL_lock:m_rwlock to ensure atomicity instead of adding additional
-  instance of my_atomic_rwlock_t and using my_atomic_rwlock* macros.
-  This makes sense since we hold MDL_lock::m_rwlock in most of the
-  places (with two important exceptions being "fast" paths in acquire
-  and release) where we are dealing with MDL_lock::m_fast_path_state
-  anyway.
-*/
-#define mysql_prlock_wrlock_if_atomic_mode_rwlocks(A) mysql_prlock_wrlock(A)
-#define mysql_prlock_unlock_if_atomic_mode_rwlocks(A) mysql_prlock_unlock(A)
-#define mysql_prlock_wrlock_if_atomic_mode_native(A)
-#else
-#define mysql_prlock_wrlock_if_atomic_mode_rwlocks(A)
-#define mysql_prlock_unlock_if_atomic_mode_rwlocks(A)
-#define mysql_prlock_wrlock_if_atomic_mode_native(A) mysql_prlock_wrlock(A)
-#endif
-
-
-  mysql_prlock_wrlock_if_atomic_mode_rwlocks(&lock->m_rwlock);
-
-        mysql_prlock_unlock_if_atomic_mode_rwlocks(&lock->m_rwlock);
-    mysql_prlock_unlock_if_atomic_mode_rwlocks(&lock->m_rwlock);
-
-  mysql_prlock_wrlock_if_atomic_mode_native(&lock->m_rwlock);
+  mysql_prlock_wrlock(&lock->m_rwlock);
-    mysql_prlock_wrlock_if_atomic_mode_rwlocks(&lock->m_rwlock);
-
-        mysql_prlock_wrlock_if_atomic_mode_native(&lock->m_rwlock);
... (truncated)
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-#include "sp_cache.h"
-my_atomic_rwlock_t opt_binlog_max_flush_queue_time_lock;
-my_atomic_rwlock_t global_query_id_lock;
-my_atomic_rwlock_t slave_open_temp_tables_lock;
-  my_atomic_rwlock_destroy(&opt_binlog_max_flush_queue_time_lock);
-  my_atomic_rwlock_destroy(&global_query_id_lock);
-  sp_cache_init();
-  my_atomic_rwlock_init(&opt_binlog_max_flush_queue_time_lock);
-  my_atomic_rwlock_init(&global_query_id_lock);
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-#include "my_atomic.h"                     /* my_atomic_rwlock_t */
+#include "my_atomic.h"                     /* my_atomic_add64 */
-extern my_atomic_rwlock_t slave_open_temp_tables_lock;
-extern my_atomic_rwlock_t opt_binlog_max_flush_queue_time_lock;
-extern my_atomic_rwlock_t global_query_id_lock;
-  query_id_t id;
-  my_atomic_rwlock_wrlock(&global_query_id_lock);
-  id= my_atomic_add64(&global_query_id, 1);
-  my_atomic_rwlock_wrunlock(&global_query_id_lock);
+  query_id_t id= my_atomic_add64(&global_query_id, 1);
```

### File: `sql/mysqld_thd_manager.cc`

**Changed lines:**
```diff
-  my_atomic_rwlock_init(&thread_running_lock);
-  my_atomic_rwlock_init(&thread_id_lock);
-  my_atomic_rwlock_destroy(&thread_running_lock);
-  my_atomic_rwlock_destroy(&thread_id_lock);
-void Global_THD_manager::inc_thread_running()
-{
-  my_atomic_rwlock_wrlock(&thread_running_lock);
-  my_atomic_add32(&num_thread_running, 1);
-  my_atomic_rwlock_wrunlock(&thread_running_lock);
-}
-
-
-void Global_THD_manager::dec_thread_running()
-{
-  my_atomic_rwlock_wrlock(&thread_running_lock);
-  my_atomic_add32(&num_thread_running, -1);
-  my_atomic_rwlock_wrunlock(&thread_running_lock);
-}
-
-
-my_thread_id Global_THD_manager::get_inc_thread_id()
-{
-  my_atomic_rwlock_wrlock(&thread_id_lock);
-  my_thread_id id= static_cast<my_thread_id>(my_atomic_add64(&thread_id, 1));
-  my_atomic_rwlock_wrunlock(&thread_id_lock);
-  return id;
-}
-
-
```

### File: `sql/mysqld_thd_manager.h`

**Changed lines:**
```diff
-#include "my_atomic.h"   // my_atomic_rwlock_t
+#include "my_atomic.h"   // my_atomic_add32
-  void inc_thread_running();
+  void inc_thread_running()
+  {
+    my_atomic_add32(&num_thread_running, 1);
+  }
-  void dec_thread_running();
+  void dec_thread_running()
+  {
+    my_atomic_add32(&num_thread_running, -1);
+  }
-  my_thread_id get_inc_thread_id();
+  my_thread_id get_inc_thread_id()
+  {
+    return static_cast<my_thread_id>(my_atomic_add64(&thread_id, 1));
+  }
-  // Guards thread_running statistics.
-  my_atomic_rwlock_t thread_running_lock;
-  // Guards thread_id
-  my_atomic_rwlock_t thread_id_lock;
-
```

### File: `sql/rpl_gtid.h`

**Changed lines:**
```diff
-    my_atomic_rwlock_init(&atomic_lock);
-#ifndef DBUG_OFF
-    my_atomic_rwlock_destroy(&atomic_lock);
-#endif
-    my_atomic_rwlock_wrlock(&atomic_lock);
-    my_atomic_rwlock_wrunlock(&atomic_lock);
-    my_atomic_rwlock_wrlock(&atomic_lock);
-    my_atomic_rwlock_wrunlock(&atomic_lock);
-    my_atomic_rwlock_wrlock(&atomic_lock);
-    my_atomic_rwlock_wrunlock(&atomic_lock);
-  /// Lock to protect my_atomic_* operations on lock_state.
-  mutable my_atomic_rwlock_t atomic_lock;
-    int32 ret;
-    my_atomic_rwlock_rdlock(&atomic_lock);
-    ret= my_atomic_load32(const_cast<volatile int32*>(&lock_state));
-    my_atomic_rwlock_rdunlock(&atomic_lock);
-    return ret;
+    return my_atomic_load32(const_cast<volatile int32*>(&lock_state));
```

### File: `sql/rpl_rli.cc`

**Changed lines:**
```diff
-    my_atomic_rwlock_init(&slave_open_temp_tables_lock);
-
-    my_atomic_rwlock_destroy(&slave_open_temp_tables_lock);
```

### File: `sql/sp_cache.cc`

**Changed lines:**
```diff
-static my_atomic_rwlock_t Cversion_lock __attribute__((unused));
-/* Initialize the SP caching once at startup */
-
-void sp_cache_init()
-{
-  my_atomic_rwlock_init(&Cversion_lock);
-}
-
-
-  my_atomic_rwlock_wrlock(&Cversion_lock);
-  my_atomic_rwlock_wrunlock(&Cversion_lock);
-  my_atomic_rwlock_rdlock(&Cversion_lock);
-  int64 version= my_atomic_load64(&Cversion);
-  my_atomic_rwlock_rdunlock(&Cversion_lock);
-  return version;
+  return my_atomic_load64(&Cversion);
```

### File: `sql/sp_cache.h`

**Changed lines:**
```diff
-  1. Application-wide init:
-    sp_cache_init();
+  1. SP execution in thread:
+  1.1 While holding sp_head* pointers:
-  2. SP execution in thread:
-  2.1 While holding sp_head* pointers:
-  
-    sp_cache_lookup(); 
-    
+    sp_cache_lookup();
+
-  
-  2.2 When not holding any sp_head* pointers:
+
+  1.2 When not holding any sp_head* pointers:
-  
-  3. Before thread exit:
+
+  2. Before thread exit:
-void sp_cache_init();
```

### File: `sql/sp_head.cc`

**Changed lines:**
```diff
-    my_atomic_rwlock_rdlock(&global_query_id_lock);
-    my_atomic_rwlock_rdunlock(&global_query_id_lock);
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
-    my_atomic_rwlock_wrlock(&slave_open_temp_tables_lock);
-    my_atomic_rwlock_wrunlock(&slave_open_temp_tables_lock);
```

### File: `storage/perfschema/CMakeLists.txt`

**Changed lines:**
```diff
-pfs_atomic.cc
```

### File: `storage/perfschema/pfs_atomic.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2009, 2010, Oracle and/or its affiliates. All rights reserved.
-
-  This program is free software; you can redistribute it and/or modify
-  it under the terms of the GNU General Public License as published by
-  the Free Software Foundation; version 2 of the License.
-
-  This program is distributed in the hope that it will be useful,
-  but WITHOUT ANY WARRANTY; without even the implied warranty of
-  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
-  GNU General Public License for more details.
-
-  You should have received a copy of the GNU General Public License
-  along with this program; if not, write to the Free Software Foundation,
-  51 Franklin Street, Suite 500, Boston, MA 02110-1335 USA */
-
-/**
-  @file storage/perfschema/pfs_atomic.cc
-  Atomic operations (implementation).
-*/
-
-#include <my_global.h>
-#include <my_pthread.h>
-#include "pfs_atomic.h"
-
-/*
-  Using SAFE_MUTEX is impossible, because of recursion.
-  - code locks mutex X
-    - P_S records the event
-      - P_S needs an atomic counter A
-        - safe mutex called for m_mutex[hash(A)]
-          - safe mutex allocates/free memory
-            - safe mutex locks THR_LOCK_malloc
-              - P_S records the event
-                - P_S needs an atomic counter B
-                  - safe mutex called for m_mutex[hash(B)]
-
-  When hash(A) == hash(B), safe_mutex complains rightly that
-  the mutex is already locked.
-  In some cases, A == B, in particular for events_waits_history_long_index.
-
-  In short, the implementation of PFS_atomic should not cause events
-  to be recorded in the performance schema.
-
-  Also, because SAFE_MUTEX redefines pthread_mutex_t, etc,
-  this code is not inlined in pfs_atomic.h, but located here in pfs_atomic.cc.
-
-  What is needed is a plain, unmodified, pthread_mutex_t.
-  This is provided by my_atomic_rwlock_t.
-*/
-
... (truncated)
```

### File: `storage/perfschema/pfs_atomic.h`

**Changed lines:**
```diff
-  /** Initialise the PFS_atomic component. */
-  static void init();
-  /** Cleanup the PFS_atomic component. */
-  static void cleanup();
-
-    int32 result;
-    rdlock(ptr);
-    result= my_atomic_load32(ptr);
-    rdunlock(ptr);
-    return result;
+    return my_atomic_load32(ptr);
-    int64 result;
-    rdlock(ptr);
-    result= my_atomic_load64(ptr);
-    rdunlock(ptr);
-    return result;
+    return my_atomic_load64(ptr);
-    uint32 result;
-    rdlock(ptr);
-    result= (uint32) my_atomic_load32((int32*) ptr);
-    rdunlock(ptr);
-    return result;
+    return (uint32) my_atomic_load32((int32*) ptr);
-    uint64 result;
-    rdlock(ptr);
-    result= (uint64) my_atomic_load64((int64*) ptr);
-    rdunlock(ptr);
-    return result;
+    return (uint64) my_atomic_load64((int64*) ptr);
-    wrlock(ptr);
-    wrunlock(ptr);
-    wrlock(ptr);
-    wrunlock(ptr);
-    wrlock(ptr);
-    wrunlock(ptr);
-    wrlock(ptr);
-    wrunlock(ptr);
-    int32 result;
-    wrlock(ptr);
-    result= my_atomic_add32(ptr, value);
-    wrunlock(ptr);
-    return result;
+    return my_atomic_add32(ptr, value);
-    int64 result;
-    wrlock(ptr);
-    result= my_atomic_add64(ptr, value);
-    wrunlock(ptr);
-    return result;
+    return my_atomic_add64(ptr, value);
-    uint32 result;
... (truncated)
```

### File: `storage/perfschema/pfs_server.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_account-oom-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_host-oom-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_instr-oom-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_instr-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_instr_class-oom-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_instr_class-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `storage/perfschema/unittest/pfs_user-oom-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `unittest/gunit/mysys_lf-t.cc`

**Changed lines:**
```diff
-  pins= lf_alloc_get_pins(&lf_allocator);
+  pins= lf_pinbox_get_pins(&lf_allocator.pinbox);
-    lf_alloc_free(pins, node1);
-    lf_alloc_free(pins, node2);
+    lf_pinbox_free(pins, node1);
+    lf_pinbox_free(pins, node2);
-  lf_alloc_put_pins(pins);
+  lf_pinbox_put_pins(pins);
```

### File: `unittest/gunit/mysys_my_atomic-t.cc`

**Changed lines:**
```diff
-my_atomic_rwlock_t rwl;
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-  my_atomic_rwlock_wrlock(&rwl);
-  my_atomic_rwlock_wrunlock(&rwl);
-  my_atomic_rwlock_wrlock(&rwl);
-  my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-  my_atomic_rwlock_wrlock(&rwl);
-  my_atomic_rwlock_wrunlock(&rwl);
-    my_atomic_rwlock_wrlock(&rwl);
-    my_atomic_rwlock_wrunlock(&rwl);
-      my_atomic_rwlock_wrlock(&rwl);
-      my_atomic_rwlock_wrunlock(&rwl);
-      my_atomic_rwlock_wrlock(&rwl);
-      my_atomic_rwlock_wrunlock(&rwl);
-  my_atomic_rwlock_init(&rwl);
-
-
-  my_atomic_rwlock_destroy(&rwl);
```
