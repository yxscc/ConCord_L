# Patch Context: MYSQL-GH-a5b73664f480

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a5b73664f48029bad478c21886e9246fe5e2865b

### Commit Message
```
[PATCH] Bug #24672442: REPLACE ATOMIC_CLASS.H WITH C++11 ATOMICS

Replace our own Atomic_* classes with C++11's std::atomic, which is portable
and lets us do away with compiler-specific intrinsics.

Longer-term, we should probably replace all of my_atomic.h with std::atomic
use, but that's a bit further ahead.

Change-Id: I420e30426b6b59a0cbc90673762b9c6db7d64add
---
 .../mysql_server/persistent_dynamic_loader.h  |   2 +-
 sql/atomic_class.h                            | 117 ------------------
 sql/binlog.cc                                 |  40 +++---
 sql/binlog.h                                  |  12 +-
 sql/log_event.cc                              |   2 +-
 sql/log_event.h                               |   4 +-
 sql/mysqld.cc                                 |   9 +-
 sql/mysqld.h                                  |   3 +-
 sql/rpl_channel_service_interface.cc          |   4 +-
 sql/rpl_gtid.h                                |  87 ++++++-------
 sql/rpl_gtid_persist.cc                       |   8 +-
 sql/rpl_gtid_persist.h                        |  10 +-
 sql/rpl_info.cc                               |   2 -
 sql/rpl_info.h                                |   4 +-
 sql/rpl_mi.cc                                 |   2 +-
 sql/rpl_mi.h                                  |  14 +--
 sql/rpl_rli.cc                                |   9 +-
 sql/rpl_rli.h                                 |   3 +-
 sql/rpl_rli_pdb.h                             |   6 +-
 sql/rpl_slave.cc                              |  12 +-
 sql/sql_base.cc                               |  23 ++--
 21 files changed, 127 insertions(+), 246 deletions(-)
 delete mode 100644 sql/atomic_class.h
```

### File: `components/mysql_server/persistent_dynamic_loader.h`

**Changed lines:**
```diff
-#endif /* MYSQL_SERVER_PERSISTENT_DYNAMIC_LOADER_H */
+#endif /* MYSQL_SERVER_PERSISTENT_DYNAMIC_LOADER_H */
```

### File: `sql/atomic_class.h`

**Changed lines:**
```diff
-/* Copyright (c) 2015, Oracle and/or its affiliates. All rights reserved.
-
-   This program is free software; you can redistribute it and/or
-   modify it under the terms of the GNU General Public License as
-   published by the Free Software Foundation; version 2 of the
-   License.
-
-   This program is distributed in the hope that it will be useful, but
-   WITHOUT ANY WARRANTY; without even the implied warranty of
-   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
-   General Public License for more details.
-
-   You should have received a copy of the GNU General Public License
-   along with this program; if not, write to the Free Software
-   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
-   02110-1301 USA */
-
-
-#ifndef ATOMIC_CLASS_H_INCLUDED
-#define ATOMIC_CLASS_H_INCLUDED
-
-#include "my_atomic.h"
-
-/**
-  Wrapper class to use C++ syntax to access atomic integers.
-*/
-#define DEFINE_ATOMIC_CLASS(NAME, SUFFIX, TYPE)                         \
-  class Atomic_##NAME                                                   \
-  {                                                                     \
-public:                                                                 \
-    /* Create a new Atomic_* object. */                                 \
-    Atomic_##NAME(TYPE n= 0)                                            \
-    {                                                                   \
-      my_atomic_store##SUFFIX(&value, n);                               \
-    }                                                                   \
-    /* Atomically read the value. */                                    \
-    TYPE atomic_get()                                                   \
-    {                                                                   \
-      return my_atomic_load##SUFFIX(&value);                            \
-    }                                                                   \
-    /* Atomically set the value. */                                     \
-    void atomic_set(TYPE n)                                             \
-    {                                                                   \
-      my_atomic_store##SUFFIX(&value, n);                               \
-    }                                                                   \
-    /* Atomically add to the value, and return the old value. */        \
-    TYPE atomic_add(TYPE n)                                             \
-    {                                                                   \
-      return my_atomic_add##SUFFIX(&value, n);                          \
-    }                                                                   \
... (truncated)
```

### File: `sql/binlog.cc`

**Changed lines:**
```diff
-  log_state.atomic_set(LOG_CLOSED);
-  m_prep_xids.atomic_set(0);
-  log_state.atomic_set(LOG_OPENED);
+  atomic_log_state = LOG_OPENED;
-  log_state.atomic_set(LOG_CLOSED);
+  atomic_log_state = LOG_CLOSED;
-  log_state.atomic_set(LOG_OPENED);
+  atomic_log_state = LOG_OPENED;
-  log_state.atomic_set(LOG_CLOSED);
+  atomic_log_state = LOG_CLOSED;
-  int result= m_prep_xids.atomic_add(1);
-  DBUG_PRINT("debug", ("m_prep_xids: %d", result + 1));
+  int result= ++m_atomic_prep_xids;
+  DBUG_PRINT("debug", ("m_atomic_prep_xids: %d", result));
-  (void) m_prep_xids.atomic_add(1);
+  m_atomic_prep_xids++;
-  int32 result= m_prep_xids.atomic_add(-1);
-  DBUG_PRINT("debug", ("m_prep_xids: %d", result - 1));
+  int32 result= --m_atomic_prep_xids;
+  DBUG_PRINT("debug", ("m_atomic_prep_xids: %d", result));
-  /* If the old value was 1, it is zero now. */
-  if (result == 1)
+  if (result == 0)
-    If m_prep_xids is not zero:
-    - We wait for storage engine commit, hence decrease m_prep_xids
+    If m_atomic_prep_xids is not zero:
+    - We wait for storage engine commit, hence decrease m_atomic_prep_xids
-     Note that at this point, log_state != LOG_CLOSED (important for is_open()).
+     Note that at this point, atomic_log_state != LOG_CLOSED
+     (important for is_open()).
-  if (log_state.atomic_get() == LOG_OPENED)
+  if (atomic_log_state == LOG_OPENED)
-    if (log_state.atomic_get() == LOG_OPENED)
+    if (atomic_log_state == LOG_OPENED)
-    log_state.atomic_set((exiting & LOG_CLOSE_TO_BE_OPENED) ? LOG_TO_BE_OPENED : LOG_CLOSED);
+    atomic_log_state =
+      (exiting & LOG_CLOSE_TO_BE_OPENED) ? LOG_TO_BE_OPENED : LOG_CLOSED;
-  log_state.atomic_set((exiting & LOG_CLOSE_TO_BE_OPENED) ? LOG_TO_BE_OPENED : LOG_CLOSED);
+  atomic_log_state =
+    (exiting & LOG_CLOSE_TO_BE_OPENED) ? LOG_TO_BE_OPENED : LOG_CLOSED;
```

### File: `sql/binlog.h`

**Changed lines:**
```diff
-#include "atomic_class.h"
+#include <atomic>
+
-  Atomic_int32 m_prep_xids;
+  std::atomic<int32> m_atomic_prep_xids{0};
-    int32 result= m_prep_xids.atomic_get();
-    return result;
+    return m_atomic_prep_xids;
-  bool is_open() { return log_state.atomic_get() != LOG_CLOSED; }
+  bool is_open() { return atomic_log_state != LOG_CLOSED; }
-  Atomic_int32 log_state; /* atomic enum_log_state */
+  std::atomic<enum_log_state> atomic_log_state{LOG_CLOSED};
```

### File: `sql/log_event.cc`

**Changed lines:**
```diff
-    rli->get_rli_description_event()->usage_counter.atomic_add(1);
+    ++rli->get_rli_description_event()->atomic_usage_counter;
```

### File: `sql/log_event.h`

**Changed lines:**
```diff
-#include "atomic_class.h"            // Atomic_int32
+#include <atomic>
-  Atomic_int32 usage_counter;
+  std::atomic<int32> atomic_usage_counter{0};
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-#include <vector>
+#include <atomic>
+#include <vector>
-Atomic_int32 slave_open_temp_tables;
+std::atomic<int32> atomic_slave_open_temp_tables{0};
-  *((int *) buf)= slave_open_temp_tables.atomic_get();
+  *((int *) buf)= atomic_slave_open_temp_tables;
-  slave_open_temp_tables.atomic_set(0);
+  atomic_slave_open_temp_tables= 0;
```

### File: `sql/mysqld.h`

**Changed lines:**
```diff
-#include "atomic_class.h"                  /* Atomic_int32 */
-extern Atomic_int32 slave_open_temp_tables;
+extern std::atomic<int32> atomic_slave_open_temp_tables;
```

### File: `sql/rpl_channel_service_interface.cc`

**Changed lines:**
```diff
-      is_stopping= likely(mi->is_stopping.atomic_get());
+      is_stopping= likely(mi->atomic_is_stopping);
-      is_stopping= likely(mi->rli->is_stopping.atomic_get());
+      is_stopping= likely(mi->rli->atomic_is_stopping);
```

### File: `sql/rpl_gtid.h`

**Changed lines:**
```diff
-#include "atomic_class.h"
+#include <atomic>
+
-    int32 old_value=
+    int32 new_value=
-      anonymous_gtid_count.atomic_add(1);
-    DBUG_PRINT("info", ("anonymous_gtid_count increased to %d", old_value + 1));
-    DBUG_ASSERT(old_value >= 0);
+      ++atomic_anonymous_gtid_count;
+    DBUG_PRINT("info", ("atomic_anonymous_gtid_count increased to %d", new_value));
+    DBUG_ASSERT(new_value >= 1);
-    int32 old_value=
+    int32 new_value=
-      anonymous_gtid_count.atomic_add(-1);
-    DBUG_PRINT("info", ("anonymous_gtid_count decreased to %d", old_value - 1));
-    DBUG_ASSERT(old_value >= 1);
+      --atomic_anonymous_gtid_count;
+    DBUG_PRINT("info", ("atomic_anonymous_gtid_count decreased to %d", new_value));
+    DBUG_ASSERT(new_value >= 0);
-    return anonymous_gtid_count.atomic_get();
+    return atomic_anonymous_gtid_count;
-    int32 old_value=
+    int32 new_value=
-      automatic_gtid_violation_count.atomic_add(1);
-    DBUG_PRINT("info", ("ongoing_automatic_gtid_violating_transaction_count increased to %d", old_value + 1));
-    DBUG_ASSERT(old_value >= 0);
+      ++atomic_automatic_gtid_violation_count;
+    DBUG_PRINT("info", ("ongoing_automatic_gtid_violating_transaction_count increased to %d", new_value));
+    DBUG_ASSERT(new_value >= 1);
-    int32 old_value=
+    int32 new_value=
-      automatic_gtid_violation_count.atomic_add(-1);
-    DBUG_PRINT("info", ("ongoing_automatic_gtid_violating_transaction_count decreased to %d", old_value - 1));
-    DBUG_ASSERT(old_value >= 1);
+      --atomic_automatic_gtid_violation_count;
+    DBUG_PRINT("info", ("ongoing_automatic_gtid_violating_transaction_count decreased to %d", new_value));
+    DBUG_ASSERT(new_value >= 0);
-    return automatic_gtid_violation_count.atomic_get();
+    return atomic_automatic_gtid_violation_count;
-    int32 old_value=
+    int32 new_value=
-      anonymous_gtid_violation_count.atomic_add(1);
-    DBUG_PRINT("info", ("ongoing_anonymous_gtid_violating_transaction_count increased to %d", old_value + 1));
-    DBUG_ASSERT(old_value >= 0);
+      ++atomic_anonymous_gtid_violation_count;
+    DBUG_PRINT("info", ("atomic_anonymous_gtid_violation_count increased to %d", new_value));
+    DBUG_ASSERT(new_value >= 1);
-    int32 old_value=
+    int32 new_value=
-      anonymous_gtid_violation_count.atomic_add(-1);
... (truncated)
```

### File: `sql/rpl_gtid_persist.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2014, 2015, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2014, 2016, Oracle and/or its affiliates. All rights reserved.
-  /* Do not protect m_count for improving transactions' concurrency */
+  /* Do not protect m_atomic_count for improving transactions' concurrency */
-    uint32 count= (uint32)m_count.atomic_add(1);
+    uint32 count= (uint32)m_atomic_count++;
-  m_count.atomic_set(0);
+  m_atomic_count= 0;
```

### File: `sql/rpl_gtid_persist.h`

**Changed lines:**
```diff
+#include <atomic>
-  Gtid_table_persistor()
-  {
-    m_count.atomic_set(0);
-  };
-  virtual ~Gtid_table_persistor() { };
+  Gtid_table_persistor() { }
+  virtual ~Gtid_table_persistor() { }
-  Atomic_int64 m_count;
+  std::atomic<int64> m_atomic_count{0};
```

### File: `sql/rpl_info.cc`

**Changed lines:**
```diff
-
-  is_stopping.atomic_set(0);
```

### File: `sql/rpl_info.h`

**Changed lines:**
```diff
-#include "atomic_class.h"         // Atomic_int32
+#include <atomic>
-  Atomic_int32 is_stopping;
+  std::atomic<bool> atomic_is_stopping{false};
```

### File: `sql/rpl_mi.cc`

**Changed lines:**
```diff
-  while (references.atomic_get() != 0)
+  while (atomic_references != 0)
```

### File: `sql/rpl_mi.h`

**Changed lines:**
```diff
-  Atomic_int32 references;
+  std::atomic<int32> atomic_references{0};
-    Increase the references to prohibit deleting a channel. This function
-    must be protected by channel_map.rdlock(). dec_reference have to be
-    called with inc_reference() together.
+    Increase the reference count to prohibit deleting a channel. This function
+    must be protected by channel_map.rdlock(). dec_reference has to be
+    called in conjunction with inc_reference().
-  void inc_reference() { references.atomic_add(1); }
+  void inc_reference() { ++atomic_references; }
-    Decrease the references. It doesn't need the protection of
+    Decrease the reference count. Doesn't need the protection of
-  void dec_reference() { references.atomic_add(-1); }
+  void dec_reference() { --atomic_references; }
```

### File: `sql/rpl_rli.cc`

**Changed lines:**
```diff
-  channel_open_temp_tables.atomic_set(0);
-  slave_open_temp_tables.atomic_add(-num_closed_temp_tables);
-  channel_open_temp_tables.atomic_add(-num_closed_temp_tables);
+  atomic_slave_open_temp_tables -= num_closed_temp_tables;
+  atomic_channel_open_temp_tables -= num_closed_temp_tables;
-      rli_description_event->usage_counter.atomic_add(-1) == 1)
+      --rli_description_event->atomic_usage_counter == 0)
-    rli_description_event->usage_counter.atomic_add(1);
+    ++rli_description_event->atomic_usage_counter;
```

### File: `sql/rpl_rli.h`

**Changed lines:**
```diff
+#include <atomic>
-  Atomic_int32 channel_open_temp_tables;
+  std::atomic<int32> atomic_channel_open_temp_tables{0};
```

### File: `sql/rpl_rli_pdb.h`

**Changed lines:**
```diff
-    Format_description_log_event::usage_counter and when it is made
+    Format_description_log_event::atomic_usage_counter and when it is made
-      DBUG_ASSERT(rli_description_event->usage_counter.atomic_get() > 0);
+      DBUG_ASSERT(rli_description_event->atomic_usage_counter > 0);
-      if (rli_description_event->usage_counter.atomic_add(-1) == 1)
+      if (--rli_description_event->atomic_usage_counter == 0)
```

### File: `sql/rpl_slave.cc`

**Changed lines:**
```diff
-  mi->is_stopping.atomic_set(1);
+  mi->atomic_is_stopping= true;
-  mi->is_stopping.atomic_set(0);
+  mi->atomic_is_stopping= false;
-  rli->is_stopping.atomic_set(1);
+  rli->atomic_is_stopping= true;
-  rli->is_stopping.atomic_set(0);
+  rli->atomic_is_stopping= false;
-  if (mi->rli->channel_open_temp_tables.atomic_get() &&
+  if (mi->rli->atomic_channel_open_temp_tables &&
-      (mi->rli->channel_open_temp_tables.atomic_get() > 0))
+      (mi->rli->atomic_channel_open_temp_tables > 0))
```

### File: `sql/sql_base.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2000, 2016 Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
-        slave_open_temp_tables.atomic_add() at one place instead of repeating
+        slave_open_temp_tables.fetch_add() at one place instead of repeating
-      slave_open_temp_tables.atomic_add(-slave_closed_temp_tables);
-      thd->rli_slave->get_c_rli()->channel_open_temp_tables.atomic_add(-slave_closed_temp_tables);
+      atomic_slave_open_temp_tables -= slave_closed_temp_tables;
+      thd->rli_slave->get_c_rli()->atomic_channel_open_temp_tables -= slave_closed_temp_tables;
-    slave_open_temp_tables.atomic_add(-slave_closed_temp_tables);
-    thd->rli_slave->get_c_rli()->channel_open_temp_tables.atomic_add(-slave_closed_temp_tables);
+    atomic_slave_open_temp_tables -= slave_closed_temp_tables;
+    thd->rli_slave->get_c_rli()->atomic_channel_open_temp_tables -= slave_closed_temp_tables;
-    DBUG_ASSERT(thd->rli_slave->get_c_rli()->channel_open_temp_tables.atomic_get() || !thd->temporary_tables);
-    slave_open_temp_tables.atomic_add(-1);
-    thd->rli_slave->get_c_rli()->channel_open_temp_tables.atomic_add(-1);
+    DBUG_ASSERT(thd->rli_slave->get_c_rli()->atomic_channel_open_temp_tables ||
+                !thd->temporary_tables);
+    --atomic_slave_open_temp_tables;
+    --thd->rli_slave->get_c_rli()->atomic_channel_open_temp_tables;
-      slave_open_temp_tables.atomic_add(1);
-      thd->rli_slave->get_c_rli()->channel_open_temp_tables.atomic_add(1);
+      ++atomic_slave_open_temp_tables;
+      ++thd->rli_slave->get_c_rli()->atomic_channel_open_temp_tables;
```
