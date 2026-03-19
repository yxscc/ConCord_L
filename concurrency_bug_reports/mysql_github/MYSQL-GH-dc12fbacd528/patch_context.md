# Patch Context: MYSQL-GH-dc12fbacd528

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/dc12fbacd528b4434ce686d797e429e8114047a9

### Commit Message
```
[PATCH] Bug#37359213 AIO::release(Slot *slot) competes with
 AIO::reserve_slot slowing down parallel writes

The AIO (Asynchronous IO) object for writes maintains a fixed size
m_slots array. A page cleaner wishing to write a dirty page
back to tablespace has to reserve a slot and describe the async
operation in it. Once the operation is done, an io write completer
thread releases the slot. As slots are a limited resource and the
number of page cleaners can grow up to 64, while the number of io
completers (by default) is just 4, a situation may arise in which
io completers have to compete for AIO::m_mutex with much more
numerous page cleaners just to be able to release the slot they
are waiting for, a problem made worse by having to wake all of them
even though just one slot become available.

This patch solves this issue by introducing ut::counting_semaphore,
which is just like std::counting_semaphore with a difference that:
- acquire(foo) will call foo() whenever it sees the counter==0, which
  can be used to trigger os_aio_simulated_wake_handler_threads
- the counter is forced to be 32-bit to ensure efficient underlying
  implementation (in particular direct use of Futex on linux, which
  unlike Windows' WaitOnAddress supports only 32-bit memory
  locations)

It also contains a fallback implementation for platforms which do not
have std::atomic<T>::wait(T) (which also happen to not have
std::counting_semaphore neither).

The way it helps is that:
1. the fast-path is implemented using atomic operations such as
fetch_add and compare_exchange_weak which does not need mutual
exclusion in the fast-path case where we have enough slots and
wait isn't necessary.
2. In case wait is necessary it is implemented via std::atomic::wait()
and notify_one() which map directly to a Futex (or WaitOnAddress)
which perhaps internally takes some mutex, but still this might be
better than what InnoDB does now (first latch m_mutex on AIO, then
latch os_event's mutex, then call pthread_* 
```

### File: `storage/innobase/include/ut0counting_semaphore.h`

**Changed lines:**
```diff
+/*****************************************************************************
+
+Copyright (c) 2024, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify it under
+the terms of the GNU General Public License, version 2.0, as published by the
+Free Software Foundation.
+
+This program is also distributed with certain software (including but not
+limited to OpenSSL) that is licensed under separate terms, as designated in a
+particular file or component or in included license documentation. The authors
+of MySQL hereby grant you an additional permission to link the program and
+your derivative works with the separately licensed software that they have
+included with MySQL.
+
+This program is distributed in the hope that it will be useful, but WITHOUT
+ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
+FOR A PARTICULAR PURPOSE. See the GNU General Public License, version 2.0,
+for more details.
+
+You should have received a copy of the GNU General Public License along with
+this program; if not, write to the Free Software Foundation, Inc.,
+51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA
+
+*****************************************************************************/
+
+#pragma once
+#include "ut0class_life_cycle.h"
+
+#include <atomic>
+#include <condition_variable>
+#include <cstdint>
+#include <mutex>
+#include <type_traits>
+
+namespace ut {
+
+namespace detail {
+/* TODO: Simplify this once all platforms support std::atomic<T>::notify_one().
+In particular gcc 10.2 which we use on ARM platforms with EL 7, still has
+no support for it, thus we provide a workaround which uses std::mutex and
+std::condition_variable. */
+
+/** A SFINAE helper type which has value=true if and only if std::atomic<T>
+supports wait(T). This is the generic fallback which sets it to false. */
+template <typename, typename = void>
+struct has_atomic_wait : std::false_type {};
+
+/** A SFINAE specialization which kicks in when std::atomic::wait(T) is
+implemented. */
... (truncated)
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
+#include "ut0counting_semaphore.h"
-  /** The event which is set to the signaled state when
-  there is space in the aio outside the ibuf segment */
-  os_event_t m_not_full;
-
-  /** The event which is set to the signaled state when
-  there are no pending i/os in this array */
+  /** The event which is set to the signaled state if and only if there are
+  no pending i/os in this array. In other words, when m_n_reserved == 0. */
-  /** Number of reserved slots in the AIO array outside
-  the ibuf segment */
-  ulint m_n_reserved;
+  /** Number of slots in the m_slots array, which are not yet promised to any
+  thread. A thread which wants to reserve a slot should first call
+  m_unused_slots.acquire(). And once the slot is no longer in use, it should
+  call m_unused_slots.release(). As this is initialized to m_slots.size(),
+  successful call to m_unused_slots.acquire() guarantees finding at least one
+  slot which can be reserved by the thread. In other words, this counter is
+  a lower bound on the number of i, s.t. m_slots[i].is_reserved==false. */
+  ut::counting_semaphore m_unused_slots;
+
+  /** Number of slots in the m_slots array, which have is_reserved==true.
+  This value is updated and checked only under m_mutex. */
+  size_t m_n_reserved;
-
-  ut_a(m_n_reserved == count);
+  ut_a_eq(count, m_n_reserved);
-  ulint reserved = m_n_reserved;
+  const auto reserved = m_n_reserved;
+  m_unused_slots.release();
-  if (m_n_reserved == m_slots.size() - 1) {
-    os_event_set(m_not_full);
-  }
-
+      m_unused_slots(n),
-  m_not_full = os_event_create();
-  os_event_destroy(m_not_full);
-  for (;;) {
-    acquire();
-
-    if (m_n_reserved != m_slots.size()) {
-      break;
-    }
-
-    release();
-
-    if (!srv_use_native_aio) {
-      /* If the handler threads are suspended,
-      wake them so that we get more slots */
-
... (truncated)
```
