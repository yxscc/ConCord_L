# Patch Context: MYSQL-GH-77e2afdaaf21

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/77e2afdaaf2193ee68f2276126351313076da9c2

### Commit Message
```
[PATCH] Bug#33542456: Mutex_lock is not movable

Problem: Mutex_lock is not movable. Makes it difficult to transfer a
Mutex_lock to an outer scope.

Solution: Make Mutex_lock movable (give it move constructor and move
assignment operator).

Change-Id: I0eacd5d1f38895070c1c59df238e602a70af757f
---
 include/mutex_lock.h           |  42 ++++++++++---
 unittest/gunit/CMakeLists.txt  |   1 +
 unittest/gunit/mutex_lock-t.cc | 110 +++++++++++++++++++++++++++++++++
 3 files changed, 143 insertions(+), 10 deletions(-)
 create mode 100644 unittest/gunit/mutex_lock-t.cc
```

### File: `include/mutex_lock.h`

**Changed lines:**
```diff
-
+#include <utility>
+  Templated to allow unit testing with mocked mutex. Not copyable since
+  ownership of a mutex cannot be shared, but movable so that ownership can be
+  transferred to a different Mutex_lock.
-class Mutex_lock {
+template <class MUTEX>
+class Generic_mutex_lock {
-  explicit Mutex_lock(mysql_mutex_t *mutex, const char *src_file, int src_line)
+  Generic_mutex_lock() noexcept = default;
+  Generic_mutex_lock(MUTEX *mutex, const char *src_file, int src_line) noexcept
-  ~Mutex_lock() {
+  ~Generic_mutex_lock() noexcept {
+  Generic_mutex_lock(const Generic_mutex_lock &) = delete;
+  Generic_mutex_lock(Generic_mutex_lock &&src) noexcept
+      : m_mutex{src.m_mutex},
+        m_src_file{src.m_src_file},
+        m_src_line{src.m_src_line} {
+    src.m_mutex = nullptr;
+    src.m_src_file = nullptr;
+    src.m_src_line = 0;
+  }
- private:
-  mysql_mutex_t *m_mutex;
-  const char *m_src_file;
-  int m_src_line;
+  Generic_mutex_lock &operator=(const Generic_mutex_lock &) = delete;
+  Generic_mutex_lock &operator=(Generic_mutex_lock &&src) noexcept {
+    Generic_mutex_lock tmp{std::move(src)};
+    std::swap(m_mutex, tmp.m_mutex);
+    m_src_file = tmp.m_src_file;
+    m_src_line = tmp.m_src_line;
+    return *this;
+  }
-  Mutex_lock(const Mutex_lock &);     /* Not copyable. */
-  void operator=(const Mutex_lock &); /* Not assignable. */
+ private:
+  MUTEX *m_mutex = nullptr;
+  const char *m_src_file = nullptr;
+  int m_src_line = 0;
+using Mutex_lock = Generic_mutex_lock<mysql_mutex_t>;
+
```

### File: `unittest/gunit/CMakeLists.txt`

**Changed lines:**
```diff
+  mutex_lock
```

### File: `unittest/gunit/mutex_lock-t.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2021, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is also distributed with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have included with MySQL.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#include <gtest/gtest.h>
+#include "include/mutex_lock.h"
+
+namespace {
+struct FakeMutex {
+  int times_locked = 0;
+  int times_unlocked = 0;
+};
+void inline_mysql_mutex_lock(FakeMutex *mm, const char *, int) {
+  ASSERT_TRUE(mm->times_locked == mm->times_unlocked);
+  ++mm->times_locked;
+}
+void inline_mysql_mutex_unlock(FakeMutex *mm, const char *, int) {
+  ASSERT_TRUE(mm->times_locked == mm->times_unlocked + 1);
+  ++mm->times_unlocked;
+}
+using FakeMutexLock = Generic_mutex_lock<FakeMutex>;
+}  // namespace
+
+namespace mutex_lock_unittest {
+TEST(MutexLockTest, DefaultConstruct) {
+  { FakeMutexLock _; }
+}
+TEST(MutexLockTest, Plain) {
+  FakeMutex mm;
+  {
+    FakeMutexLock _{&mm, __FILE__, __LINE__};
+    EXPECT_EQ(1, mm.times_locked);
... (truncated)
```
