# Patch Context: MYSQL-GH-be8348a7c3e8

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/be8348a7c3e8510b998a063065b626a459631b32

### Commit Message
```
[PATCH] BUG#34849343 Aligned_atomic not working as intended -
 aligned_alloc

Problem
-------
The Aligned_atomic class in sql/memory/aligned_atomic.h was created with the
intention to align and pad a std::atomic<T> object so that it starts at the
beginning of a cache line and is padded so that it fills the entire cache
line. The intended use case was to ensure that an array of Aligned_atomic
objects keeps the elements in contiguous memory but different cache lines,
eliminating false sharing.

Aligned_atomic is implemented by constructing a new char* buffer the size of
a cache line, and then in-place-construct a std::atomic<T> at the beginning
of the buffer. It keeps a std::atomic<T>* as a member; this member is aligned
to the cache line size.

This only has performance impact, no functional defect.

Analysis / Root-cause analysis
------------------------------
This implementation does not seem meet the intentions, AFAIU:
- There is a call to `new` for each Aligned_atomic object. So the elements
are not contiguous.
- The pointer to the buffer is aligned, but not the buffer itself. So it is
possible that the buffer begins in the middle of a cache line and extends
into the next cache line. In fact, if the alignment is smaller than the size
of the atomic type, an std::atomic may intersect with two cache lines, and if
two such objects end up adjacent to each other, there can be false sharing.
More likely, there can be false sharing between the Aligned_atomic and some
object of another type.

The major drawback is probably that the construction of an array of
Aligned_atomic will allocate many small objects instead of one big, which
uses more memory and CPU than necessary.

Solution
--------
Object std::atomic<T> is allocated using placement new operator in aligned memory.

Change-Id: I3a5f002959137a8d2a47b1dd6229b2d5cb82a030
---
 include/my_aligned_malloc.h               | 55 ++++++++++++++++
 mysys/CMakeLists.txt                      |  1 +
 mysys/my_aligned_malloc.cc   
```

### File: `include/my_aligned_malloc.h`

**Changed lines:**
```diff
+/* Copyright (c) 2022 Oracle and/or its affiliates.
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
+  GNU General Public License, version 2.0, for more details.
+
+  You should have received a copy of the GNU General Public License
+  along with this program; if not, write to the Free Software
+  Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+#ifndef __MY_ALIGNED_MALLOC_H__
+#define __MY_ALIGNED_MALLOC_H__
+
+#include <cstddef>
+
+/**
+ Function allocates size bytes and returns a pointer to the allocated memory.
+ Size and alignment parameters depend on platform on which the function is
+ executed. Please check posix_memalign, memalign and _aligned_malloc functions
+ for details. To conform with all platforms size should be multiple of aligment
+ and aligment should be power of two.
+
+ We can use C++17 aligned new/aligned delete on non-windows platforms once the
+ minimum supported version of tcmalloc becomes >= 2.6.2. Right now TC malloc
+ crashes.
+
+ @param[in] size Multiple of alignment.
+ @param[in] alignment Memory aligment, which must be power of two.
+
+ @return Pointer to allocated memory.
+
+ @see my_aligned_free
+*/
+void *my_aligned_malloc(size_t size, size_t alignment);
+
+/**
+ Free allocated memory using my_aligned_malloc function.
+
... (truncated)
```

### File: `mysys/CMakeLists.txt`

**Changed lines:**
```diff
+  my_aligned_malloc.cc
```

### File: `mysys/my_aligned_malloc.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2022 Oracle and/or its affiliates.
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
+  GNU General Public License, version 2.0, for more details.
+
+  You should have received a copy of the GNU General Public License
+  along with this program; if not, write to the Free Software
+  Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+#include "my_aligned_malloc.h"
+
+#include "config.h"
+
+#if defined(HAVE_POSIX_MEMALIGN)
+#include <stdlib.h>
+#elif defined(HAVE_MEMALIGN)
+#include <memory.h>
+#elif defined(HAVE_ALIGNED_MALLOC)
+#include <malloc.h>
+#include <cstdlib>
+#else
+#error "Missing implementation for posix_memalign, memalign or _aligned_malloc"
+#endif
+
+void *my_aligned_malloc(size_t size, size_t alignment) {
+  void *ptr = nullptr;
+#if defined(HAVE_POSIX_MEMALIGN)
+  /* Linux */
+  if (posix_memalign(&ptr, alignment, size)) {
+    return nullptr;
+  }
+#elif defined(HAVE_MEMALIGN)
+  /* Solaris */
+  ptr = memalign(alignment, size);
+  if (ptr == NULL) {
+    return NULL;
+  }
+#elif defined(HAVE_ALIGNED_MALLOC)
... (truncated)
```

### File: `sql/memory/aligned_atomic.h`

**Changed lines:**
```diff
-namespace memory {
+#include "my_aligned_malloc.h"
+namespace memory {
-  std::atomic<T> *operator->() const;
+  std::atomic<T> *operator->();
+  /*
+    Pointer operator that allows the access to the underlying `std::atomic<T>`
+    object.
+
+    @return The const pointer to the underlying `std::atomic<T>` object.
+   */
+  const std::atomic<T> *operator->() const;
-  std::atomic<T> &operator*() const;
+  std::atomic<T> &operator*();
+  /*
+    Dereference operator that allows the access to the underlying
+    `std::atomic<T>` object.
+
+    @return The const reference to the underlying `std::atomic<T>` object.
+   */
+  const std::atomic<T> &operator*() const;
-  alignas(std::max_align_t) unsigned char *m_storage{nullptr};
+  void *m_storage{nullptr};
-    : m_storage_size{memory::minimum_cacheline_for<std::atomic<T>>()},
-      m_storage{new unsigned char[m_storage_size]},
-      m_underlying{new (this->m_storage) std::atomic<T>()} {}
+    : m_storage_size{memory::minimum_cacheline_for<std::atomic<T>>()} {
+  m_storage = my_aligned_malloc(m_storage_size, cache_line_size());
+  m_underlying = new (this->m_storage) std::atomic<T>();
+}
-memory::Aligned_atomic<T>::Aligned_atomic(Aligned_atomic<T> &&rhs)
-    : m_storage_size{rhs.m_storage_size}, m_underlying{rhs.m_underlying} {
-  delete[] this->m_storage;
+memory::Aligned_atomic<T>::Aligned_atomic(Aligned_atomic<T> &&rhs) {
+  if (this->m_underlying != nullptr) {
+    this->m_underlying->~atomic();
+  }
+  my_aligned_free(this->m_storage);
-  rhs.m_storage_size = 0;
+  this->m_storage_size = rhs.m_storage_size;
+  this->m_underlying = rhs.m_underlying;
+  rhs.m_storage_size = 0;
-    this->m_underlying = nullptr;
-  delete[] this->m_storage;
+  my_aligned_free(this->m_storage);
+  this->m_underlying = nullptr;
-  delete[] this->m_storage;
-  this->m_storage_size = rhs.m_storage_size;
+  if (this->m_underlying != nullptr) {
+    this->m_underlying->~atomic();
... (truncated)
```

### File: `unittest/gunit/memory/aligned_atomic-t.cc`

**Changed lines:**
```diff
+#define private public
+#undef private
+TEST_F(Aligned_atomic_test, minimum_cacheline_for) {
+  EXPECT_EQ(memory::minimum_cacheline_for<char>(), memory::cache_line_size());
+  EXPECT_EQ(memory::minimum_cacheline_for<int>(), memory::cache_line_size());
+  EXPECT_EQ(memory::minimum_cacheline_for<std::atomic<bool>>(),
+            memory::cache_line_size());
+  EXPECT_EQ(memory::minimum_cacheline_for<std::atomic<int>>(),
+            memory::cache_line_size());
+}
+
+TEST_F(Aligned_atomic_test, aligned_allocation) {
+  memory::Aligned_atomic<int> atm1{1};
+  EXPECT_EQ((unsigned long)atm1.m_underlying % memory::cache_line_size(), 0);
+
+  memory::Aligned_atomic<bool> atm2{true};
+  EXPECT_EQ((unsigned long)atm2.m_underlying % memory::cache_line_size(), 0);
+
+  memory::Aligned_atomic<short> atm3{0};
+  EXPECT_EQ((unsigned long)atm3.m_underlying % memory::cache_line_size(), 0);
+}
+
+TEST_F(Aligned_atomic_test, aligned_allocation_array) {
+  static const int array_size = 10;
+  memory::Aligned_atomic<int> atm[array_size];
+
+  for (int i = 0; i < array_size; i++)
+    EXPECT_EQ((unsigned long)atm[i].m_underlying % memory::cache_line_size(),
+              0);
+}
+
```
