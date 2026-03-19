# Patch Context: MYSQL-GH-b4fee85bcd11

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b4fee85bcd1199f6c29c268f13489a34aa9c3b2d

### Commit Message
```
[PATCH] Bug#31575084 data-race on quarantine_

Problem
=======

The quarantine thread in the round-robin routing strategy checks
if a backend is reachable again.

Adding a backend to quarantine and checking if a backend is
quarantined may happen in different threads and is only partially
protected by a mutex.

When running routertest_component_logging:

- TSAN reports data-race on 'quarantine_'

Change
======

- remove quarantine_manager_mutex as it is unused.
- use quarantine_mutex in all places where quarantine_ is accessed.
- refactored the quarantined data into its own class
- added stdx::monitor

RB: 24736
---
 .../include/mysql/harness/stdx/monitor.h      | 104 ++++++++++++++++++
 router/src/harness/tests/CMakeLists.txt       |   1 +
 router/src/harness/tests/test_stdx_monitor.cc |  87 +++++++++++++++
 router/src/routing/src/dest_round_robin.cc    |  81 ++++++++------
 router/src/routing/src/dest_round_robin.h     |  39 ++++---
 5 files changed, 263 insertions(+), 49 deletions(-)
 create mode 100644 router/src/harness/include/mysql/harness/stdx/monitor.h
 create mode 100644 router/src/harness/tests/test_stdx_monitor.cc
```

### File: `router/src/harness/include/mysql/harness/stdx/monitor.h`

**Changed lines:**
```diff
+/*
+  Copyright (c) 2020, Oracle and/or its affiliates.
+
+  This program is free software; you can redistribute it and/or modify
+  it under the terms of the GNU General Public License, version 2.0,
+  as published by the Free Software Foundation.
+
+  This program is also distributed with certain software (including
+  but not limited to OpenSSL) that is licensed under separate terms,
+  as designated in a particular file or component or in included license
+  documentation.  The authors of MySQL hereby grant you an additional
+  permission to link the program and your derivative works with the
+  separately licensed software that they have included with MySQL.
+
+  This program is distributed in the hope that it will be useful,
+  but WITHOUT ANY WARRANTY; without even the implied warranty of
+  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+  GNU General Public License for more details.
+
+  You should have received a copy of the GNU General Public License
+  along with this program; if not, write to the Free Software
+  Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
+*/
+
+#ifndef MYSQL_HARNESS_STDX_MONITOR_H_INCLUDED
+#define MYSQL_HARNESS_STDX_MONITOR_H_INCLUDED
+
+#include <condition_variable>
+#include <mutex>
+#include <utility>  // move
+
+/**
+ * Monitor pattern.
+ *
+ * implemented based on Herb Sutters example.
+ */
+template <class T>
+class Monitor {
+ public:
+  Monitor(T t) : t_{std::move(t)} {}
+
+  template <class F>
+  auto operator()(F f) const {
+    std::lock_guard<std::mutex> lk{mtx_};
+
+    return f(t_);
+  }
+
+ protected:
+  mutable T t_;
... (truncated)
```

### File: `router/src/harness/tests/CMakeLists.txt`

**Changed lines:**
```diff
+  test_stdx_monitor.cc
```

### File: `router/src/harness/tests/test_stdx_monitor.cc`

**Changed lines:**
```diff
+/*
+  Copyright (c) 2020, Oracle and/or its affiliates.
+
+  This program is free software; you can redistribute it and/or modify
+  it under the terms of the GNU General Public License, version 2.0,
+  as published by the Free Software Foundation.
+
+  This program is also distributed with certain software (including
+  but not limited to OpenSSL) that is licensed under separate terms,
+  as designated in a particular file or component or in included license
+  documentation.  The authors of MySQL hereby grant you an additional
+  permission to link the program and your derivative works with the
+  separately licensed software that they have included with MySQL.
+
+  This program is distributed in the hope that it will be useful,
+  but WITHOUT ANY WARRANTY; without even the implied warranty of
+  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+  GNU General Public License for more details.
+
+  You should have received a copy of the GNU General Public License
+  along with this program; if not, write to the Free Software
+  Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
+*/
+
+#include "mysql/harness/stdx/monitor.h"
+
+#include <thread>
+
+#include <gmock/gmock.h>
+
+using namespace std::chrono_literals;
+
+template <class T>
+class MoveOnly {
+ public:
+  using value_type = T;
+
+  MoveOnly(value_type v) : v_{v} {}
+
+  MoveOnly(const MoveOnly &rhs) = delete;
+  MoveOnly &operator=(const MoveOnly &rhs) = delete;
+
+  MoveOnly(MoveOnly &&rhs) = default;
+  MoveOnly &operator=(MoveOnly &&rhs) = default;
+
+  value_type value() const { return v_; }
+  void value(value_type v) { v_ = v; }
+
+ private:
+  value_type v_;
... (truncated)
```

### File: `router/src/routing/src/dest_round_robin.cc`

**Changed lines:**
```diff
-static constexpr std::chrono::milliseconds kQuarantinedConnectTimeout(1 * 1000);
+static constexpr auto kQuarantinedConnectTimeout = 1000ms;
-static const int kQuarantineCleanupInterval = 3;
+static const auto kQuarantineCleanupInterval = 3s;
-static const int kTimeoutQuarantineConditional = 2;
+static const auto kTimeoutQuarantineConditional = 2s;
-  condvar_quarantine_.notify_one();
+
+  quarantine_([](auto &q) { q.notify_one(); });
-  if (!is_quarantined(index)) {
-    log_debug("Quarantine destination server %s (index %zu)",
-              destinations_.at(index).str().c_str(), index);
-    quarantined_.push_back(index);
-    condvar_quarantine_.notify_one();
-  }
+
+  quarantine_([this, index](auto &q) {
+    if (!q.has(index)) {
+      log_debug("Quarantine destination server %s (index %zu)",
+                destinations_.at(index).str().c_str(), index);
+
+      q.add(index);
+      q.notify_one();
+    }
+  });
+std::vector<size_t> Quarantine::quarantined() const { return quarantined_; }
+
+void Quarantine::add(size_t ndx) { quarantined_.push_back(ndx); }
+
+bool Quarantine::has(size_t ndx) const {
+  const auto it = std::find(quarantined_.begin(), quarantined_.end(), ndx);
+
+  return it != quarantined_.end();
+}
+
+size_t Quarantine::size() const { return quarantined_.size(); }
+
+bool Quarantine::empty() const { return quarantined_.empty(); }
+
+void Quarantine::erase(size_t ndx) {
+  quarantined_.erase(std::remove(quarantined_.begin(), quarantined_.end(), ndx),
+                     quarantined_.end());
+}
+
-  mutex_quarantine_.lock();
+  auto cpy_quarantined(
+      quarantine_([](auto const &q) { return q.quarantined(); }));
+
-  if (quarantined_.empty()) {
-    mutex_quarantine_.unlock();
... (truncated)
```

### File: `router/src/routing/src/dest_round_robin.h`

**Changed lines:**
```diff
+#include <condition_variable>
+#include <mutex>
+#include "mysql/harness/stdx/monitor.h"
+class Quarantine {
+ public:
+  std::vector<size_t> quarantined() const;
+
+  void add(size_t ndx);
+
+  bool has(size_t ndx) const;
+
+  void erase(size_t ndx);
+
+  size_t size() const;
+
+  bool empty() const;
+
+ private:
+  std::vector<size_t> quarantined_;
+};
+
-    return std::find(quarantined_.begin(), quarantined_.end(), index) !=
-           quarantined_.end();
+    return quarantine_([=](auto &q) { return q.has(index); });
-  /** @brief Adds server to quarantine
+  /**
+   * Adds server to quarantine.
-  /** @brief List of destinations which are quarantined */
-  std::vector<size_t> quarantined_;
-
-  /** @brief Conditional variable blocking quarantine manager thread */
-  std::condition_variable condvar_quarantine_;
-
-  /** @brief Mutex for quarantine manager thread */
-  std::mutex mutex_quarantine_manager_;
-
-  /** @brief Mutex for updating quarantine */
-  std::mutex mutex_quarantine_;
+  WaitableMonitor<Quarantine> quarantine_{Quarantine{}};
```
