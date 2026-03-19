# Patch Context: MYSQL-GH-e0fda50df666

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e0fda50df6661e53878559b48b1d4ec3b1eff0db

### Commit Message
```
[PATCH] Bug #25959028: REPLACE MY_ATOMIC WITH C++11 STD::ATOMIC

Replace all use of my_atomic_* with C++11 std::atomic, and remove the old
my_atomic files.

Change-Id: Ib5b560b770b22dcd0a68caebefcc6647907c5d68
---
 client/dump/abstract_crawler.cc               |   2 +
 client/dump/object_queue.h                    |   2 +
 client/dump/simple_id_generator.h             |   4 +-
 .../mysql_server/log_builtins_filter.cc       |   2 +-
 include/atomic/gcc_atomic.h                   |  94 --------
 include/atomic/gcc_sync.h                     | 112 ---------
 include/atomic/generic-msvc.h                 | 141 -----------
 include/atomic/solaris.h                      | 123 ----------
 include/my_atomic.h                           |  84 +++----
 .../connection_control/connection_control.cc  |   7 +-
 .../connection_control_coordinator.cc         |   7 +-
 .../connection_control_data.h                 |   5 +-
 plugin/connection_control/connection_delay.h  |  33 ++-
 plugin/keyring/keyring-test/keyring-test.cc   |  13 +-
 plugin/rewriter/rewriter_plugin.cc            |   7 +-
 plugin/version_token/version_token.cc         |  19 +-
 .../include/pipeline_stats.h                  |  14 +-
 .../include/plugin_server_include.h           |   1 -
 .../group_replication/src/pipeline_stats.cc   |  44 ++--
 rapid/unittest/gunit/xplugin/stubs/misc.cc    |   4 +-
 sql/auth/sql_auth_cache.cc                    |  16 +-
 sql/auth/sql_auth_cache.h                     |   9 +-
 sql/binlog.cc                                 |  12 +-
 sql/binlog.h                                  |   5 +-
 sql/mdl.cc                                    |  30 ++-
 sql/mysqld.cc                                 |   2 +-
 sql/mysqld.h                                  |   7 +-
 sql/rpl_gtid.h                                |  17 +-
 sql/rpl_mts_submode.cc                        |  10 +-
 sql/rpl_mts_submode.h                         |   9 +-
 sql/rpl_rli.h                                 |   2 +-
 sql/rpl_rli_p
```

### File: `client/dump/abstract_crawler.cc`

**Changed lines:**
```diff
+
+#include <atomic>
```

### File: `client/dump/object_queue.h`

**Changed lines:**
```diff
+
+#include <atomic>
```

### File: `client/dump/simple_id_generator.h`

**Changed lines:**
```diff
-#include <atomic>
-
+#include <atomic>
+
```

### File: `components/mysql_server/log_builtins_filter.cc`

**Changed lines:**
```diff
-      my_atomic_add32(&r->match_count, 1);
+      ++r->match_count;
```

### File: `include/atomic/gcc_atomic.h`

**Changed lines:**
```diff
-#ifndef GCC_ATOMIC_INCLUDED
-#define GCC_ATOMIC_INCLUDED
-
-/* Copyright (c) 2016, Oracle and/or its affiliates. All rights reserved.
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
-/* New GCC __atomic builtins introduced in GCC 4.7 */
-
-static inline int my_atomic_cas32(int32 volatile *a, int32 *cmp, int32 set)
-{
-  return __atomic_compare_exchange_n(a, cmp, set, 0,
-                                     __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST);
-}
-
-static inline int my_atomic_cas64(int64 volatile *a, int64 *cmp, int64 set)
-{
-  return __atomic_compare_exchange_n(a, cmp, set, 0,
-                                     __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST);
-}
-
-static inline int my_atomic_casptr(void * volatile *a, void **cmp, void *set)
-{
-  return __atomic_compare_exchange_n(a, cmp, set, 0,
-                                     __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST);
-}
-
-static inline int32 my_atomic_add32(int32 volatile *a, int32 v)
-{
-  return __atomic_fetch_add(a, v, __ATOMIC_SEQ_CST);
-}
-
-static inline int64 my_atomic_add64(int64 volatile *a, int64 v)
-{
-  return __atomic_fetch_add(a, v, __ATOMIC_SEQ_CST);
-}
-
-static inline int32 my_atomic_fas32(int32 volatile *a, int32 v)
-{
... (truncated)
```

### File: `include/atomic/gcc_sync.h`

**Changed lines:**
```diff
-#ifndef GCC_SYNC_INCLUDED
-#define GCC_SYNC_INCLUDED
-
-/* Copyright (c) 2008, 2017, Oracle and/or its affiliates. All rights reserved.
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
-/**
-  @file include/atomic/gcc_sync.h
-*/
-
-#include "my_inttypes.h"
-
-/* Old GCC __sync builtins introduced in GCC 4.1 */
-
-static inline int my_atomic_cas32(int32 volatile *a, int32 *cmp, int32 set)
-{
-  int32 cmp_val= *cmp;
-  int32 sav= __sync_val_compare_and_swap(a, cmp_val, set);
-  int ret= (sav == cmp_val);
-  if (!ret)
-    *cmp = sav;
-  return ret;
-}
-
-static inline int my_atomic_cas64(int64 volatile *a, int64 *cmp, int64 set)
-{
-  int64 cmp_val= *cmp;
-  int64 sav= __sync_val_compare_and_swap(a, cmp_val, set);
-  int ret= (sav == cmp_val);
-  if (!ret)
-    *cmp = sav;
-  return ret;
-}
-
-static inline int my_atomic_casptr(void * volatile *a, void **cmp, void *set)
-{
-  void *cmp_val= *cmp;
-  void *sav= __sync_val_compare_and_swap(a, cmp_val, set);
... (truncated)
```

### File: `include/atomic/generic-msvc.h`

**Changed lines:**
```diff
-#ifndef ATOMIC_MSC_INCLUDED
-#define ATOMIC_MSC_INCLUDED
-
-/* Copyright (c) 2006, 2017, Oracle and/or its affiliates. All rights reserved.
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
-/**
-  @file include/atomic/generic-msvc.h
-*/
-
-#include <windows.h>
-
-#include "my_inttypes.h"
-
-static inline int my_atomic_cas32(int32 volatile *a, int32 *cmp, int32 set)
-{
-  int32 initial_cmp= *cmp;
-  int32 initial_a= InterlockedCompareExchange((volatile LONG*)a,
-                                              set, initial_cmp);
-  int ret= (initial_a == initial_cmp);
-  if (!ret)
-    *cmp= initial_a;
-  return ret;
-}
-
-static inline int my_atomic_cas64(int64 volatile *a, int64 *cmp, int64 set)
-{
-  int64 initial_cmp= *cmp;
-  int64 initial_a= InterlockedCompareExchange64((volatile LONGLONG*)a,
-                                                (LONGLONG)set,
-                                                (LONGLONG)initial_cmp);
-  int ret= (initial_a == initial_cmp);
-  if (!ret)
-    *cmp= initial_a;
-  return ret;
-}
-
-static inline int my_atomic_casptr(void * volatile *a, void **cmp, void *set)
... (truncated)
```

### File: `include/atomic/solaris.h`

**Changed lines:**
```diff
-#ifndef ATOMIC_SOLARIS_INCLUDED
-#define ATOMIC_SOLARIS_INCLUDED
-
-/* Copyright (c) 2008, 2017, Oracle and/or its affiliates. All rights reserved.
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
-/**
-  @file include/atomic/solaris.h
-*/
-
-#include <atomic.h>
-
-#include "my_inttypes.h"
-
-#if defined(__GNUC__)
-#define atomic_typeof(T,V)      __typeof__(V)
-#else
-#define atomic_typeof(T,V)      T
-#endif
-
-static inline int my_atomic_cas32(int32 volatile *a, int32 *cmp, int32 set)
-{
-  int ret;
-  atomic_typeof(uint32_t, *cmp) sav;
-  sav= atomic_cas_32((volatile uint32_t *)a, (uint32_t)*cmp, (uint32_t)set);
-  ret= (sav == *cmp);
-  if (!ret)
-    *cmp= sav;
-  return ret;
-}
-
-static inline int my_atomic_cas64(int64 volatile *a, int64 *cmp, int64 set)
-{
-  int ret;
-  atomic_typeof(uint64_t, *cmp) sav;
-  sav= atomic_cas_64((volatile uint64_t *)a, (uint64_t)*cmp, (uint64_t)set);
-  ret= (sav == *cmp);
-  if (!ret)
... (truncated)
```

### File: `include/my_atomic.h`

**Changed lines:**
```diff
-/* Copyright (c) 2006, 2016, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2006, 2017, Oracle and/or its affiliates. All rights reserved.
-/*
-  This header defines five atomic operations:
-
-  my_atomic_add#(&var, what)
-    'Fetch and Add'
-    add 'what' to *var, and return the old value of *var
-
-  my_atomic_fas#(&var, what)
-    'Fetch And Store'
-    store 'what' in *var, and return the old value of *var
-
-  my_atomic_cas#(&var, &old, new)
-    An odd variation of 'Compare And Set/Swap'
-    if *var is equal to *old, then store 'new' in *var, and return TRUE
-    otherwise store *var in *old, and return FALSE
-    Usually, &old should not be accessed if the operation is successful.
-
-  my_atomic_load#(&var)
-    return *var
-
-  my_atomic_store#(&var, what)
-    store 'what' in *var
-
-  '#' is substituted by a size suffix - 32, 64, or ptr
-  (e.g. my_atomic_add64, my_atomic_fas32, my_atomic_casptr).
-*/
+#if defined(_MSC_VER)
-#include "my_config.h"
+#include <windows.h>
-  We choose implementation as follows:
-  ------------------------------------
-  On Windows using Visual C++ the native implementation should be
-  preferrable. When using gcc we prefer the Solaris implementation
-  before the gcc because of stability preference, we choose gcc
-  builtins if available. If neither Visual C++ or gcc we still choose
-  the Solaris implementation on Solaris (mainly for SunStudio compilers).
-*/
-#if defined(_MSC_VER)
-#  include "atomic/generic-msvc.h"  // IWYU pragma: export
-#elif defined(HAVE_SOLARIS_ATOMIC)
-#  include "atomic/solaris.h"  // IWYU pragma: export
-#elif defined(HAVE_GCC_SYNC_BUILTINS)
-/* Use old __sync by default */
-#  include "atomic/gcc_sync.h"  // IWYU pragma: export
-#elif defined(HAVE_GCC_ATOMIC_BUILTINS)
-/* Use __atomic on e.g. powerpc */
-#  include "atomic/gcc_atomic.h"  // IWYU pragma: export
-#else
... (truncated)
```

### File: `plugin/connection_control/connection_control.cc`

**Changed lines:**
```diff
-#include <my_atomic.h>
-  int64 existing_value= my_atomic_load64(&g_variables.min_connection_delay);
+  int64 existing_value= g_variables.min_connection_delay;
-  my_atomic_store64(&g_variables.max_connection_delay, (int64)new_value);
+  g_variables.max_connection_delay= (int64)new_value;
-  int64 current_val= my_atomic_load64(&g_statistics.stats_array[STAT_CONNECTION_DELAY_TRIGGERED]);
+  int64 current_val= g_statistics.stats_array[STAT_CONNECTION_DELAY_TRIGGERED].load();
```

### File: `plugin/connection_control/connection_control_coordinator.cc`

**Changed lines:**
```diff
-#include <my_atomic.h>
+#include <atomic>
+
-            my_atomic_add64(&g_statistics.stats_array[status_var], 1);
+            ++g_statistics.stats_array[status_var];
-            my_atomic_store64(&g_statistics.stats_array[status_var], 0);
+            g_statistics.stats_array[status_var].store(0);
```

### File: `plugin/connection_control/connection_control_data.h`

**Changed lines:**
```diff
+#include <atomic>
+
+#include "my_inttypes.h"
-    volatile int64 stats_array[STAT_LAST];
+    std::atomic<int64> stats_array[STAT_LAST];
```

### File: `plugin/connection_control/connection_delay.h`

**Changed lines:**
```diff
+#include <atomic>
+
-#include <my_atomic.h>                  /* my_atomic_* */
-      m_count= 1;
-      int64 result= my_atomic_load64((volatile int64*)&m_count);
-      return result;
+      return m_count.load();
-      my_atomic_add64((volatile int64*)&m_count, 1);
+      ++m_count;
-      my_atomic_store64(&m_count, 0);
+      m_count.store(0);
-    volatile int64 m_count;
+    std::atomic<int64> m_count;
-      my_atomic_store64(&m_threshold, threshold);
+      m_threshold.store(threshold);
-      int64 result= my_atomic_load64(&m_threshold);
-      return result;
+      return m_threshold.load();
-        min ? my_atomic_store64(&m_min_delay, new_value) :
-        my_atomic_store64(&m_max_delay, new_value);
+        min ? m_min_delay.store(new_value) : m_max_delay.store(new_value);
-      int64 result= my_atomic_load64(&m_max_delay);
-      return result;
+      return m_max_delay.load();
-      int64 result= my_atomic_load64(&m_min_delay);
-      return result;
+      return m_min_delay.load();
-    volatile int64 m_threshold;
+    std::atomic<int64> m_threshold;
-    volatile int64 m_min_delay;
+    std::atomic<int64> m_min_delay;
-    volatile int64 m_max_delay;
+    std::atomic<int64> m_max_delay;
```

### File: `plugin/keyring/keyring-test/keyring-test.cc`

**Changed lines:**
```diff
+#include <atomic>
-int number_of_keys_added= 0;
+std::atomic<int> number_of_keys_added{0};
-int number_of_keys_generated= 0;
+std::atomic<int> number_of_keys_generated{0};
-      my_atomic_add32(&number_of_keys_generated,1);
+      ++number_of_keys_generated;
-      my_atomic_add32(&number_of_keys_added,1);
+      ++number_of_keys_added;
-      my_atomic_add32(&number_of_keys_fetched,1);
+      ++number_of_keys_fetched;
-      my_atomic_add32(&number_of_keys_removed,1);
+      ++number_of_keys_removed;
```

### File: `plugin/rewriter/rewriter_plugin.cc`

**Changed lines:**
```diff
-#include <my_atomic.h>
+
+#include <atomic>
-static long long status_var_number_rewritten_queries;
+static std::atomic<long long> status_var_number_rewritten_queries;
-    my_atomic_add64(&status_var_number_rewritten_queries, 1);
+    ++status_var_number_rewritten_queries;
```

### File: `plugin/version_token/version_token.cc`

**Changed lines:**
```diff
+
+#include <atomic>
-static volatile int64 session_number= 1;
+static std::atomic<int64> session_number{1};
-  volatile int32 m_value;
+  std::atomic<int32> m_value;
-    actual_value= my_atomic_load32(&m_value);
+    actual_value= m_value.load();
-    my_atomic_store32(&m_value, new_val);
+    m_value.store(new_val);
-  ulonglong tmp_token_number= (ulonglong)
-                              my_atomic_load64((volatile int64 *) &session_number);
+  ulonglong tmp_token_number= (ulonglong) session_number.load();
-  my_atomic_add64((volatile int64 *) &session_number, 1);
+  ++session_number;
-      my_atomic_add64((volatile int64 *) &session_number, 1);
+      ++session_number;
-      my_atomic_add64((volatile int64 *) &session_number, 1);
+      ++session_number;
```

### File: `rapid/plugin/group_replication/include/pipeline_stats.h`

**Changed lines:**
```diff
-  int32 m_transactions_waiting_apply;
-  int64 m_transactions_certified;
-  int64 m_transactions_applied;
-  int64 m_transactions_local;
+  std::atomic<int32> m_transactions_waiting_apply;
+  std::atomic<int64> m_transactions_certified;
+  std::atomic<int64> m_transactions_applied;
+  std::atomic<int64> m_transactions_local;
-  int32 m_holds_in_period;
+  std::atomic<int32> m_holds_in_period;
-  int64 m_quota_used;
-  int64 m_quota_size;
+  std::atomic<int64> m_quota_used;
+  std::atomic<int64> m_quota_size;
```

### File: `rapid/plugin/group_replication/include/plugin_server_include.h`

**Changed lines:**
```diff
-#include <my_atomic.h>
```

### File: `rapid/plugin/group_replication/src/pipeline_stats.cc`

**Changed lines:**
```diff
-  my_atomic_add32(&m_transactions_waiting_apply, 1);
+  ++m_transactions_waiting_apply;
-  my_atomic_add32(&m_transactions_waiting_apply, -1);
+  ++m_transactions_waiting_apply;
-  my_atomic_add64(&m_transactions_certified, 1);
+  ++m_transactions_certified;
-  my_atomic_add64(&m_transactions_applied, 1);
+  ++m_transactions_applied;
-  my_atomic_add64(&m_transactions_local, 1);
+  ++m_transactions_local;
-      my_atomic_load32(&m_transactions_waiting_apply),
-      my_atomic_load64(&m_transactions_certified),
-      my_atomic_load64(&m_transactions_applied),
-      my_atomic_load64(&m_transactions_local));
+      m_transactions_waiting_apply.load(),
+      m_transactions_certified.load(),
+      m_transactions_applied.load(),
+      m_transactions_local.load());
-  int32 holds= my_atomic_fas32(&m_holds_in_period, 0);
+  int32 holds= m_holds_in_period.exchange(0);
-      int64 quota_size= my_atomic_fas64(&m_quota_size, 0);
-      int64 quota_used= my_atomic_fas64(&m_quota_used, 0);
+      int64 quota_size= m_quota_size.exchange(0);
+      int64 quota_used= m_quota_used.exchange(0);
-        my_atomic_store64(&m_quota_size, quota_size > 1 ? quota_size : 1);
+        m_quota_size.store(quota_size > 1 ? quota_size : 1);
-        my_atomic_store64(&m_quota_size, quota_size);
+        m_quota_size.store(quota_size);
-      my_atomic_store64(&m_quota_used, 0);
+      m_quota_used.store(0);
-      my_atomic_store64(&m_quota_size, 0);
-      my_atomic_store64(&m_quota_used, 0);
+      m_quota_size.store(0);
+      m_quota_used.store(0);
-    my_atomic_add32(&m_holds_in_period, 1);
+    ++m_holds_in_period;
-                     my_atomic_load64(&m_quota_size),
-                     my_atomic_load64(&m_quota_used));
+                     m_quota_size.load(),
+                     m_quota_used.load());
-  int64 quota_size= my_atomic_load64(&m_quota_size);
-  int64 quota_used= my_atomic_add64(&m_quota_used, 1);
+  int64 quota_size= m_quota_size.load();
+  int64 quota_used= ++m_quota_used;
```

### File: `rapid/unittest/gunit/xplugin/stubs/misc.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-int32 volatile connection_events_loop_aborted_flag;;
+std::atomic<int32> connection_events_loop_aborted_flag;
```

### File: `sql/auth/sql_auth_cache.cc`

**Changed lines:**
```diff
-  m_reference_count= map.m_reference_count;
+  m_reference_count= map.m_reference_count.load();
-  my_atomic_add32(&m_reference_count, 1);
+  ++m_reference_count;
-  my_atomic_add32(&m_reference_count, -1);
+  --m_reference_count;
-  my_atomic_add64((volatile int64 *)&m_role_graph_version, 1);
+  ++m_role_graph_version;
-  uint64 version= (uint64)my_atomic_load64((volatile int64 *)&m_role_graph_version);
-  return version;
+  return m_role_graph_version.load();
-  uint32 size= (uint32)my_atomic_load32((volatile int32 *)&m_cache.count);
-  return size;
+  return m_cache.count.load();
-  uint64 version= my_atomic_load64((volatile int64 *)&m_role_graph_version);
+  uint64 version= m_role_graph_version.load();
```

### File: `sql/auth/sql_auth_cache.h`

**Changed lines:**
```diff
+
+#include <atomic>
-#include "my_atomic.h"
-    return my_atomic_load32(&m_reference_count);
+    return m_reference_count.load();
-  volatile int32 m_reference_count;
+  std::atomic<int32> m_reference_count;
-  volatile uint64 m_role_graph_version;
+  std::atomic<uint64> m_role_graph_version;
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
-  my_atomic_add32(&m_size, count);
+  m_size+= count;
-  DBUG_ASSERT(my_atomic_load32(&m_size) > 0);
-  my_atomic_add32(&m_size, -1);
+  DBUG_ASSERT(m_size.load() > 0);
+  --m_size;
-  DBUG_PRINT("info", ("fetched queue of %d transactions", my_atomic_load32(&m_size)));
+  DBUG_PRINT("info", ("fetched queue of %d transactions", m_size.load()));
-  DBUG_ASSERT(my_atomic_load32(&m_size) >= 0);
-  my_atomic_store32(&m_size, 0);
+  DBUG_ASSERT(m_size.load() >= 0);
+  m_size.store(0);
```

### File: `sql/binlog.h`

**Changed lines:**
```diff
-#include "my_atomic.h"
-      return my_atomic_load32(&m_size);
+      return m_size.load();
-    int32 m_size;
+    std::atomic<int32> m_size;
```

### File: `sql/mdl.cc`

**Changed lines:**
```diff
+#include <atomic>
-#include "my_atomic.h"
-    my_atomic_add32(&m_unused_lock_objects, -1);
+    --m_unused_lock_objects;
-    int32 unused_locks= my_atomic_add32(&m_unused_lock_objects, 1) + 1;
+    int32 unused_locks= ++m_unused_lock_objects;
-    return m_unused_lock_objects;
+    return m_unused_lock_objects.load();
-  volatile int32 m_unused_lock_objects;
+  std::atomic<int32> m_unused_lock_objects;
-
-    @note Needs to be volatile in order to be compatible with our
-          my_atomic_*() API.
-  volatile fast_path_state_t m_fast_path_state;
+  std::atomic<fast_path_state_t> m_fast_path_state;
-    Wrapper for my_atomic_cas64 operation on m_fast_path_state member
+    Wrapper for atomic compare-and-swap operation on m_fast_path_state member
-    return my_atomic_cas64(&m_fast_path_state, old_state, new_state);
+    return atomic_compare_exchange_strong(
+      &m_fast_path_state, old_state, new_state);
-    Wrapper for my_atomic_add64 operation on m_fast_path_state member
+    Wrapper for atomic add operation on m_fast_path_state member
-    fast_path_state_t old_state= my_atomic_add64(&m_fast_path_state, value);
+    fast_path_state_t old_state= m_fast_path_state.fetch_add(value);
-    my_atomic_store64(&m_fast_path_state, 0);
+    m_fast_path_state.store(0);
-      my_atomic_add32(&m_unused_lock_objects, 1);
+      ++m_unused_lock_objects;
-      *unused_locks= my_atomic_add32(&m_unused_lock_objects, -1) - 1;
+      *unused_locks= --m_unused_lock_objects;
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-int32 volatile connection_events_loop_aborted_flag;
+std::atomic<int32> connection_events_loop_aborted_flag;
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-#include "my_atomic.h"
-extern MYSQL_PLUGIN_IMPORT int32 volatile connection_events_loop_aborted_flag;
+extern MYSQL_PLUGIN_IMPORT std::atomic<int32> connection_events_loop_aborted_flag;
-  return my_atomic_load32(&connection_events_loop_aborted_flag);
+  return connection_events_loop_aborted_flag.load();
-  my_atomic_store32(&connection_events_loop_aborted_flag, value);
+  connection_events_loop_aborted_flag.store(value);
```

### File: `sql/rpl_gtid.h`

**Changed lines:**
```diff
-#include "my_atomic.h"          // my_atomic_add32
-    my_atomic_store32(&lock_state, 0);
+    lock_state.store(0);
-    my_atomic_add32(&lock_state, 1);
+    ++lock_state;
-    my_atomic_store32(&lock_state, -1);
+    lock_state.store(-1);
-    int val= my_atomic_load32(&lock_state);
+    int val= lock_state.load();
-      my_atomic_add32(&lock_state, -1);
+      --lock_state;
-      my_atomic_store32(&lock_state, 0);
+      lock_state.store(0);
-  int32 lock_state;
+  std::atomic<int32> lock_state;
-    return my_atomic_load32(const_cast<volatile int32*>(&lock_state));
+    return lock_state.load();
```

### File: `sql/rpl_mts_submode.cc`

**Changed lines:**
```diff
-    my_atomic_store64(&last_lwm_timestamp, lwm_estim);
+    last_lwm_timestamp.store(lwm_estim);
-  my_atomic_store64(&min_waited_timestamp, last_committed_arg);
+  min_waited_timestamp.store(last_committed_arg);
-    my_atomic_store64(&min_waited_timestamp, SEQ_UNINIT);  // reset waiting flag
+    min_waited_timestamp.store(SEQ_UNINIT);  // reset waiting flag
-    my_atomic_add64(&rli->mts_total_wait_overlap, diff_timespec(&ts[1], &ts[0]));
+    rli->mts_total_wait_overlap+= diff_timespec(&ts[1], &ts[0]);
-    my_atomic_store64(&min_waited_timestamp, SEQ_UNINIT);
+    min_waited_timestamp.store(SEQ_UNINIT);
```

### File: `sql/rpl_mts_submode.h`

**Changed lines:**
```diff
+
+#include <atomic>
-#include "my_atomic.h"
-  longlong last_lwm_timestamp;
+  std::atomic<longlong> last_lwm_timestamp;
-  longlong min_waited_timestamp;
+  std::atomic<longlong> min_waited_timestamp;
-    return my_atomic_load64(&last_lwm_timestamp);
+    return last_lwm_timestamp.load();
```

### File: `sql/rpl_rli.h`

**Changed lines:**
```diff
-  longlong mts_total_wait_overlap; // Waiting time corresponding to above
+  std::atomic<longlong> mts_total_wait_overlap; // Waiting time corresponding to above
```

### File: `sql/rpl_rli_pdb.cc`

**Changed lines:**
```diff
+#include <atomic>
-#include "my_atomic.h"
-    my_atomic_store32(&ptr_g->done, 1);
+    ptr_g->done.store(1);
-      my_atomic_load64(&mts_submode->min_waited_timestamp);
+      mts_submode->min_waited_timestamp.load();
-        my_atomic_load32(&ptr_g->done) == 0)
+        ptr_g->done.load() == 0)
-    if (my_atomic_load32(&ptr_g->done) == 0)
+    if (ptr_g->done.load() == 0)
```

### File: `sql/rpl_rli_pdb.h`

**Changed lines:**
```diff
+#include <atomic>
+
+  st_slave_job_group() {}
+
+  /*
+    We need a custom copy constructor and assign operator because std::atomic<T>
+    is not copy-constructible.
+  */
+  st_slave_job_group(const st_slave_job_group &other)
+    : group_master_log_name(other.group_master_log_name),
+      group_master_log_pos(other.group_master_log_pos),
+      group_relay_log_name(other.group_relay_log_name),
+      group_relay_log_pos(other.group_relay_log_pos),
+      worker_id(other.worker_id),
+      worker(other.worker),
+      total_seqno(other.total_seqno),
+      master_log_pos(other.master_log_pos),
+      checkpoint_seqno(other.checkpoint_seqno),
+      checkpoint_log_pos(other.checkpoint_log_pos),
+      checkpoint_log_name(other.checkpoint_log_name),
+      checkpoint_relay_log_pos(other.checkpoint_relay_log_pos),
+      checkpoint_relay_log_name(other.checkpoint_relay_log_name),
+      done(other.done.load()),
+      shifted(other.shifted),
+      ts(other.ts),
+#ifndef DBUG_OFF
+      notified(other.notified),
+#endif
+      last_committed(other.last_committed),
+      sequence_number(other.sequence_number),
+      new_fd_event(other.new_fd_event) {}
+
+  st_slave_job_group &operator=(const st_slave_job_group &other)
+  {
+    group_master_log_name= other.group_master_log_name;
+    group_master_log_pos= other.group_master_log_pos;
+    group_relay_log_name= other.group_relay_log_name;
+    group_relay_log_pos= other.group_relay_log_pos;
+    worker_id= other.worker_id;
+    worker= other.worker;
+    total_seqno= other.total_seqno;
+    master_log_pos= other.master_log_pos;
+    checkpoint_seqno= other.checkpoint_seqno;
+    checkpoint_log_pos= other.checkpoint_log_pos;
+    checkpoint_log_name= other.checkpoint_log_name;
+    checkpoint_relay_log_pos= other.checkpoint_relay_log_pos;
+    checkpoint_relay_log_name= other.checkpoint_relay_log_name;
+    done.store(other.done.load());
+    shifted= other.shifted;
+    ts= other.ts;
... (truncated)
```

### File: `sql/rpl_slave.cc`

**Changed lines:**
```diff
-                 rli->mts_total_wait_overlap,
+                 rli->mts_total_wait_overlap.load(),
-                      rli->mts_total_wait_overlap,
+                      rli->mts_total_wait_overlap.load(),
```

### File: `sql/rpl_trx_tracking.cc`

**Changed lines:**
```diff
-  retval= my_atomic_load64(&state);
+  retval= state.load();
-  while (!(cas_rc= my_atomic_cas64(&state, &old_val, new_val)) &&
+  while (!(cas_rc= atomic_compare_exchange_strong(&state, &old_val, new_val)) &&
```

### File: `sql/rpl_trx_tracking.h`

**Changed lines:**
```diff
+
+#include <atomic>
-  int64 state;
+  std::atomic<int64> state;
+  Logical_clock(const Logical_clock& other)
+    : state(other.state.load()), offset(other.offset) {}
+
```

### File: `sql/sql_class.cc`

**Changed lines:**
```diff
-#include "my_atomic.h"
-PSI_thread* THD::get_psi()
-{
-  void *addr= & m_psi;
-  void * volatile * typed_addr= static_cast<void * volatile *>(addr);
-  void *ptr;
-  ptr= my_atomic_loadptr(typed_addr);
-  return static_cast<PSI_thread*>(ptr);
-}
-
-void THD::set_psi(PSI_thread *psi)
-{
-  void *addr= & m_psi;
-  void * volatile * typed_addr= static_cast<void * volatile *>(addr);
-  my_atomic_storeptr(typed_addr, psi);
-}
-
```

### File: `sql/sql_class.h`

**Changed lines:**
```diff
-  void set_psi(PSI_thread *psi);
+  void set_psi(PSI_thread *psi)
+  {
+    m_psi= psi;
+  }
+
-  PSI_thread* get_psi();
+  PSI_thread* get_psi()
+  {
+    return m_psi;
+  }
-  PSI_thread* m_psi;
+  std::atomic<PSI_thread*> m_psi;
```

### File: `storage/perfschema/CMakeLists.txt`

**Changed lines:**
```diff
-pfs_atomic.h
```

### File: `storage/perfschema/ha_perfschema.cc`

**Changed lines:**
```diff
-#include "my_atomic.h"
```

### File: `storage/perfschema/pfs_account.h`

**Changed lines:**
```diff
+#include <atomic>
+
-    PFS_atomic::store_32(&m_refcount, 1);
+    m_refcount.store(1);
-    return PFS_atomic::load_32(&m_refcount);
+    return m_refcount.load();
-    PFS_atomic::add_32(&m_refcount, 1);
+    ++m_refcount;
-    PFS_atomic::add_32(&m_refcount, -1);
+    --m_refcount;
-  int m_refcount;
+  std::atomic<int> m_refcount;
```

### File: `storage/perfschema/pfs_atomic.h`

**Changed lines:**
```diff
-/* Copyright (c) 2009, 2017, Oracle and/or its affiliates. All rights reserved.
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
-#ifndef PFS_ATOMIC_H
-#define PFS_ATOMIC_H
-
-/**
-  @file storage/perfschema/pfs_atomic.h
-  Atomic operations (declarations).
-*/
-
-#include <my_atomic.h>
-
-/** Helper for atomic operations. */
-class PFS_atomic
-{
-public:
-  /** Atomic load. */
-  static inline int32
-  load_32(int32 *ptr)
-  {
-    return my_atomic_load32(ptr);
-  }
-
-  /** Atomic load. */
-  static inline int64
-  load_64(int64 *ptr)
-  {
-    return my_atomic_load64(ptr);
-  }
-
-  /** Atomic load. */
-  static inline uint32
-  load_u32(uint32 *ptr)
-  {
-    return (uint32)my_atomic_load32((int32 *)ptr);
-  }
-
... (truncated)
```

### File: `storage/perfschema/pfs_buffer_container.h`

**Changed lines:**
```diff
+#include <atomic>
+
-    monotonic = PFS_atomic::add_u32(&m_monotonic.m_u32, 1);
+    monotonic = m_monotonic.m_u32++;
-      monotonic = PFS_atomic::add_u32(&m_monotonic.m_u32, 1);
+      monotonic = m_monotonic.m_u32++;
-  PFS_cacheline_uint32 m_monotonic;
+  PFS_cacheline_atomic_uint32 m_monotonic;
-    array->m_monotonic.m_u32 = 0;
+    array->m_monotonic.m_u32.store(0);
-    m_monotonic.m_u32 = 0;
-    m_max_page_index.m_u32 = 0;
+    m_monotonic.m_u32.store(0);
+    m_max_page_index.m_u32.store(0);
-    ulong page_count = PFS_atomic::load_u32(&m_max_page_index.m_u32);
+    ulong page_count = m_max_page_index.m_u32.load();
-    void *addr;
-    void *volatile *typed_addr;
-    void *ptr;
-
-    current_page_count = PFS_atomic::load_u32(&m_max_page_index.m_u32);
+    current_page_count = m_max_page_index.m_u32.load();
-      monotonic = PFS_atomic::load_u32(&m_monotonic.m_u32);
+      monotonic = m_monotonic.m_u32.load();
-        addr = &m_pages[index];
-        typed_addr = static_cast<void *volatile *>(addr);
-        ptr = my_atomic_loadptr(typed_addr);
-        array = static_cast<array_type *>(ptr);
+        array = m_pages[index].load();
-        monotonic = PFS_atomic::add_u32(&m_monotonic.m_u32, 1);
+        monotonic = m_monotonic.m_u32++;
-      addr = &m_pages[current_page_count];
-      typed_addr = static_cast<void *volatile *>(addr);
-      ptr = my_atomic_loadptr(typed_addr);
-      array = static_cast<array_type *>(ptr);
+      array= m_pages[current_page_count].load();
-        ptr = my_atomic_loadptr(typed_addr);
-        array = static_cast<array_type *>(ptr);
+        array= m_pages[current_page_count].load();
-          ptr = array;
-          my_atomic_storeptr(typed_addr, ptr);
+          m_pages[current_page_count].store(array);
-          PFS_atomic::add_u32(&m_max_page_index.m_u32, 1);
+          ++m_max_page_index.m_u32;
-  PFS_cacheline_uint32 m_monotonic;
-  PFS_cacheline_uint32 m_max_page_index;
+  PFS_cacheline_atomic_uint32 m_monotonic;
+  PFS_cacheline_atomic_uint32 m_max_page_index;
-  array_type *m_pages[PFS_PAGE_COUNT];
+  std::atomic<array_type *> m_pages[PFS_PAGE_COUNT];
```

### File: `storage/perfschema/pfs_digest.cc`

**Changed lines:**
```diff
-static PFS_ALIGNED PFS_cacheline_uint32 digest_monotonic_index;
+static PFS_ALIGNED PFS_cacheline_atomic_uint32 digest_monotonic_index;
-  PFS_atomic::store_u32(&digest_monotonic_index.m_u32, 1);
+  digest_monotonic_index.m_u32.store(1);
-    safe_index =
-      PFS_atomic::add_u32(&digest_monotonic_index.m_u32, 1) % digest_max;
+    safe_index = digest_monotonic_index.m_u32++ % digest_max;
-  PFS_atomic::store_u32(&digest_monotonic_index.m_u32, 1);
+  digest_monotonic_index.m_u32.store(1);
```

### File: `storage/perfschema/pfs_events_stages.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-PFS_ALIGNED PFS_cacheline_uint32 events_stages_history_long_index;
+PFS_ALIGNED PFS_cacheline_atomic_uint32 events_stages_history_long_index;
-  PFS_atomic::store_u32(&events_stages_history_long_index.m_u32, 0);
+  events_stages_history_long_index.m_u32.store(0);
-  uint index = PFS_atomic::add_u32(&events_stages_history_long_index.m_u32, 1);
+  uint index = events_stages_history_long_index.m_u32++;
-  PFS_atomic::store_u32(&events_stages_history_long_index.m_u32, 0);
+  events_stages_history_long_index.m_u32.store(0);
```

### File: `storage/perfschema/pfs_events_stages.h`

**Changed lines:**
```diff
+#include <atomic>
+
-extern PFS_ALIGNED PFS_cacheline_uint32 events_stages_history_long_index;
+extern PFS_ALIGNED PFS_cacheline_atomic_uint32 events_stages_history_long_index;
```

### File: `storage/perfschema/pfs_events_statements.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-PFS_ALIGNED PFS_cacheline_uint32 events_statements_history_long_index;
+PFS_ALIGNED PFS_cacheline_atomic_uint32 events_statements_history_long_index;
-  PFS_atomic::store_u32(&events_statements_history_long_index.m_u32, 0);
+  events_statements_history_long_index.m_u32.store(0);
-  uint index =
-    PFS_atomic::add_u32(&events_statements_history_long_index.m_u32, 1);
+  uint index = events_statements_history_long_index.m_u32++;
-  PFS_atomic::store_u32(&events_statements_history_long_index.m_u32, 0);
+  events_statements_history_long_index.m_u32.store(0);
```

### File: `storage/perfschema/pfs_events_statements.h`

**Changed lines:**
```diff
+#include <atomic>
+
-extern PFS_ALIGNED PFS_cacheline_uint32 events_statements_history_long_index;
+extern PFS_ALIGNED PFS_cacheline_atomic_uint32
+  events_statements_history_long_index;
```

### File: `storage/perfschema/pfs_events_transactions.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-PFS_ALIGNED PFS_cacheline_uint32 events_transactions_history_long_index;
+PFS_ALIGNED PFS_cacheline_atomic_uint32 events_transactions_history_long_index;
-  PFS_atomic::store_u32(&events_transactions_history_long_index.m_u32, 0);
+  events_transactions_history_long_index.m_u32.store(0);
-  uint index =
-    PFS_atomic::add_u32(&events_transactions_history_long_index.m_u32, 1);
+  uint index = events_transactions_history_long_index.m_u32++;
-  PFS_atomic::store_u32(&events_transactions_history_long_index.m_u32, 0);
+  events_transactions_history_long_index.m_u32.store(0);
```

### File: `storage/perfschema/pfs_events_transactions.h`

**Changed lines:**
```diff
+#include <atomic>
+
-extern PFS_cacheline_uint32 events_transactions_history_long_index;
+extern PFS_cacheline_atomic_uint32 events_transactions_history_long_index;
```

### File: `storage/perfschema/pfs_events_waits.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-PFS_ALIGNED PFS_cacheline_uint32 events_waits_history_long_index;
+PFS_ALIGNED PFS_cacheline_atomic_uint32 events_waits_history_long_index;
-  PFS_atomic::store_u32(&events_waits_history_long_index.m_u32, 0);
+  events_waits_history_long_index.m_u32.store(0);
-  uint index = PFS_atomic::add_u32(&events_waits_history_long_index.m_u32, 1);
+  uint index = events_waits_history_long_index.m_u32++;
-  PFS_atomic::store_u32(&events_waits_history_long_index.m_u32, 0);
+  events_waits_history_long_index.m_u32.store(0);
```

### File: `storage/perfschema/pfs_events_waits.h`

**Changed lines:**
```diff
+#include <atomic>
+
-extern PFS_ALIGNED PFS_cacheline_uint32 events_waits_history_long_index;
+extern PFS_ALIGNED PFS_cacheline_atomic_uint32 events_waits_history_long_index;
```

### File: `storage/perfschema/pfs_global.h`

**Changed lines:**
```diff
-  A @c uint32 variable, guaranteed to be alone in a CPU cache line.
+  An atomic @c uint32 variable, guaranteed to be alone in a CPU cache line.
-struct PFS_cacheline_uint32
+struct PFS_cacheline_atomic_uint32
-  uint32 m_u32;
-  char m_full_cache_line[PFS_CACHE_LINE_SIZE - sizeof(uint32)];
+  std::atomic<uint32> m_u32;
+  char m_full_cache_line[PFS_CACHE_LINE_SIZE - sizeof(std::atomic<uint32>)];
-  PFS_cacheline_uint32() : m_u32(0)
+  PFS_cacheline_atomic_uint32() : m_u32(0)
-  A @c uint64 variable, guaranteed to be alone in a CPU cache line.
+  An atomic @c uint64 variable, guaranteed to be alone in a CPU cache line.
-struct PFS_cacheline_uint64
+struct PFS_cacheline_atomic_uint64
-  uint64 m_u64;
-  char m_full_cache_line[PFS_CACHE_LINE_SIZE - sizeof(uint64)];
+  std::atomic<uint64> m_u64;
+  char m_full_cache_line[PFS_CACHE_LINE_SIZE - sizeof(std::atomic<uint64>)];
-  PFS_cacheline_uint64() : m_u64(0)
+  PFS_cacheline_atomic_uint64() : m_u64(0)
```

### File: `storage/perfschema/pfs_host.cc`

**Changed lines:**
```diff
-  static PFS_ALIGNED PFS_cacheline_uint32 monotonic;
-
```

### File: `storage/perfschema/pfs_host.h`

**Changed lines:**
```diff
+#include <atomic>
+
-    PFS_atomic::store_32(&m_refcount, 1);
+    m_refcount.store(1);
-    return PFS_atomic::load_32(&m_refcount);
+    return m_refcount.load();
-    PFS_atomic::add_32(&m_refcount, 1);
+    ++m_refcount;
-    PFS_atomic::add_32(&m_refcount, -1);
+    --m_refcount;
-  int m_refcount;
+  std::atomic<int> m_refcount;
```

### File: `storage/perfschema/pfs_instr.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-static PFS_ALIGNED PFS_cacheline_uint64 thread_internal_id_counter;
+static PFS_ALIGNED PFS_cacheline_atomic_uint64 thread_internal_id_counter;
-  thread_internal_id_counter.m_u64 = 0;
+  thread_internal_id_counter.m_u64.store(0);
-    pfs->m_thread_internal_id =
-      PFS_atomic::add_u64(&thread_internal_id_counter.m_u64, 1);
+    pfs->m_thread_internal_id = thread_internal_id_counter.m_u64++;
```

### File: `storage/perfschema/pfs_instr_class.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-static uint32 mutex_class_dirty_count = 0;
-static uint32 mutex_class_allocated_count = 0;
-static uint32 rwlock_class_dirty_count = 0;
-static uint32 rwlock_class_allocated_count = 0;
-static uint32 cond_class_dirty_count = 0;
-static uint32 cond_class_allocated_count = 0;
+static std::atomic<uint32> mutex_class_dirty_count{0};
+static std::atomic<uint32> mutex_class_allocated_count{0};
+static std::atomic<uint32> rwlock_class_dirty_count{0};
+static std::atomic<uint32> rwlock_class_allocated_count{0};
+static std::atomic<uint32> cond_class_dirty_count{0};
+static std::atomic<uint32> cond_class_allocated_count{0};
-static uint32 thread_class_dirty_count = 0;
-static uint32 thread_class_allocated_count = 0;
+static std::atomic<uint32> thread_class_dirty_count{0};
+static std::atomic<uint32> thread_class_allocated_count{0};
-static uint32 file_class_dirty_count = 0;
-static uint32 file_class_allocated_count = 0;
+static std::atomic<uint32> file_class_dirty_count{0};
+static std::atomic<uint32> file_class_allocated_count{0};
-static uint32 stage_class_dirty_count = 0;
-static uint32 stage_class_allocated_count = 0;
+static std::atomic<uint32> stage_class_dirty_count{0};
+static std::atomic<uint32> stage_class_allocated_count{0};
-static uint32 statement_class_dirty_count = 0;
-static uint32 statement_class_allocated_count = 0;
+static std::atomic<uint32> statement_class_dirty_count{0};
+static std::atomic<uint32> statement_class_allocated_count{0};
-static uint32 socket_class_dirty_count = 0;
-static uint32 socket_class_allocated_count = 0;
+static std::atomic<uint32> socket_class_dirty_count{0};
+static std::atomic<uint32> socket_class_allocated_count{0};
-static uint32 memory_class_dirty_count = 0;
-static uint32 memory_class_allocated_count = 0;
+static std::atomic<uint32> memory_class_dirty_count{0};
+static std::atomic<uint32> memory_class_allocated_count{0};
-  void *addr = &that->m_race_lock_stat;
-  void *volatile *typed_addr = static_cast<void *volatile *>(addr);
-  void *ptr;
-
-  /* Atomic Load */
-  ptr = my_atomic_loadptr(typed_addr);
-
-  PFS_table_share_lock *pfs;
-  pfs = static_cast<PFS_table_share_lock *>(ptr);
-  return pfs;
+  return that->m_race_lock_stat.load();
... (truncated)
```

### File: `storage/perfschema/pfs_instr_class.h`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-    PFS_atomic::store_32(&m_refcount, 1);
+    m_refcount.store(1);
-    return PFS_atomic::load_32(&m_refcount);
+    return m_refcount.load();
-    PFS_atomic::add_32(&m_refcount, 1);
+    ++m_refcount;
-    PFS_atomic::add_32(&m_refcount, -1);
+    --m_refcount;
-  int m_refcount;
+  std::atomic<int> m_refcount;
-  PFS_table_share_lock *m_race_lock_stat;
+  std::atomic<PFS_table_share_lock *> m_race_lock_stat;
-  PFS_table_share_index *m_race_index_stat[MAX_INDEXES + 1];
+  std::atomic<PFS_table_share_index *> m_race_index_stat[MAX_INDEXES + 1];
```

### File: `storage/perfschema/pfs_lock.h`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
-  uint32 m_version_state;
+  std::atomic<uint32> m_version_state;
-    uint32 copy;
-
-    copy = PFS_atomic::load_u32(&m_version_state);
+    uint32 copy = m_version_state.load();
-    uint32 copy;
-
-    copy = PFS_atomic::load_u32(&m_version_state);
+    uint32 copy = m_version_state.load();
-    uint32 old_val;
-
-    old_val = PFS_atomic::load_u32(&m_version_state);
+    uint32 old_val = m_version_state.load();
-    bool pass;
-    pass = PFS_atomic::cas_u32(&m_version_state, &old_val, new_val);
+    bool pass = atomic_compare_exchange_strong(
+      &m_version_state, &old_val, new_val);
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    uint32 copy = PFS_atomic::load_u32(&m_version_state);
+    uint32 copy = m_version_state.load();
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    PFS_atomic::store_u32(&m_version_state, new_val);
+    m_version_state.store(new_val);
-    copy->m_version_state = PFS_atomic::load_u32(&m_version_state);
+    copy->m_version_state = m_version_state.load();
-    version_state = PFS_atomic::load_u32(&m_version_state);
+    version_state = m_version_state.load();
-    uint32 version_state;
-
-    version_state = PFS_atomic::load_u32(&m_version_state);
+    uint32 version_state = m_version_state.load();
```

### File: `storage/perfschema/pfs_memory.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
```

### File: `storage/perfschema/pfs_status.cc`

**Changed lines:**
```diff
+#include <atomic>
+
-#include "pfs_atomic.h"
```

### File: `storage/perfschema/pfs_user.h`

**Changed lines:**
```diff
+#include <atomic>
+
-    PFS_atomic::store_32(&m_refcount, 1);
+    m_refcount.store(1);
-    return PFS_atomic::load_32(&m_refcount);
+    return m_refcount.load();
-    PFS_atomic::add_32(&m_refcount, 1);
+    ++m_refcount;
-    PFS_atomic::add_32(&m_refcount, -1);
+    --m_refcount;
-  int m_refcount;
+  std::atomic<int> m_refcount;
```

### File: `storage/perfschema/unittest/pfs_timer-t.cc`

**Changed lines:**
```diff
-  PFS_atomic::init();
-
-
-  PFS_atomic::cleanup();
```

### File: `unittest/gunit/CMakeLists.txt`

**Changed lines:**
```diff
-  mysys_my_atomic
```

### File: `unittest/gunit/mysys_my_atomic-t.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2006, 2017, Oracle and/or its affiliates. All rights reserved.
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
-#include <gtest/gtest.h>
-#include <my_atomic.h>
-#include <my_sys.h>
-#include <atomic>
-
-#include "my_compiler.h"
-#include "my_config.h"
-#include "my_inttypes.h"
-
-
-namespace mysys_my_atomic_unittest {
-
-#include "thr_template.cc"
-
-volatile int32 b32;
-volatile int32  c32;
-
-// SUPPRESS_UBSAN: integer overflow when generating random data.
-extern "C" void *test_atomic_add(void *arg) SUPPRESS_UBSAN;
-
-/* add and sub a random number in a loop. Must get 0 at the end */
-extern "C" void *test_atomic_add(void *arg)
-{
-  int m= (*(int *)arg)/2;
-  int32 x;
-  for (x= ((int)(intptr)(&m)); m ; m--)
-  {
-    x= (x*m+0x87654321) & INT_MAX32;
-    my_atomic_add32(&bad, x);
-
-    my_atomic_add32(&bad, -x);
-  }
-  mysql_mutex_lock(&mutex);
-  if (!--running_threads) mysql_cond_signal(&cond);
-  mysql_mutex_unlock(&mutex);
... (truncated)
```
