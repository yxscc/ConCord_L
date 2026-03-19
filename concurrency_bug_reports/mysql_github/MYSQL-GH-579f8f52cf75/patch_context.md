# Patch Context: MYSQL-GH-579f8f52cf75

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/579f8f52cf75306479aaf4e04462f9ad75988226

### Commit Message
```
[PATCH] Bug#23280649 REPLACE BOOST::ATOMICS WITH STD::ATOMICS

Issue:
======
InnoDB is using boost::atomics in its code and this needs to be replaced
with std::atomics as std::atomics is the standard in C++11.

Fix:
====
Replaced boost::atomics with std::atomics.

RB: 12771
Reviewed-by: Sunny Bains <Sunny.Bains@oracle.com>
Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
---
 storage/innobase/CMakeLists.txt              |  30 ----
 storage/innobase/include/ut0lock_free_hash.h | 140 ++++++++-----------
 2 files changed, 62 insertions(+), 108 deletions(-)
```

### File: `storage/innobase/CMakeLists.txt`

**Changed lines:**
```diff
-SET(INNODB_BOOST_ATOMICS_SOURCES
-  btr/btr0btr.cc
-  buf/buf0buf.cc
-  buf/buf0lru.cc
-  handler/ha_innodb.cc
-  handler/i_s.cc)
-
-# ut0lock_free_hash.h uses boost::atomics
-# Solaris Studio generates dependencies on
-# boost::atomics::detail::lockpool::scoped_lock::scoped_lock
-IF (CMAKE_CXX_COMPILER_ID STREQUAL "SunPro")
-  LIST(APPEND INNOBASE_SOURCES
-    ${BOOST_SOURCES_DIR}/libs/atomic/src/lockpool.cpp)
-  LIST(APPEND INNODB_BOOST_ATOMICS_SOURCES
-    ${BOOST_SOURCES_DIR}/libs/atomic/src/lockpool.cpp)
-ENDIF()
-
-# Boost atomics triggers bogus warning in GCC, see
-# https://gcc.gnu.org/bugzilla/show_bug.cgi?id=61489
-MY_CHECK_CXX_COMPILER_FLAG("-Wmissing-field-initializers" HAVE_MISSING_FIELD_INITIALIZERS)
-IF(HAVE_MISSING_FIELD_INITIALIZERS)
-  ADD_COMPILE_FLAGS(${INNODB_BOOST_ATOMICS_SOURCES}
-    COMPILE_FLAGS "-Wno-missing-field-initializers")
-ENDIF()
-
-
-ADD_COMPILE_FLAGS(
-  ${INNODB_BOOST_ATOMICS_SOURCES}
-  COMPILE_FLAGS -I${BOOST_PATCHES_DIR} -I${BOOST_INCLUDE_DIR}
-)
```

### File: `storage/innobase/include/ut0lock_free_hash.h`

**Changed lines:**
```diff
-Copyright (c) 2015, 2015, Oracle and/or its affiliates. All Rights Reserved.
+Copyright (c) 2015, 2016, Oracle and/or its affiliates. All Rights Reserved.
-#include <boost/atomic.hpp>
+#include <atomic>
-/* Enable this to implement a stats gathering inside ut_lock_free_hash_t.
-It causes significant performance slowdown. */
-#if 0
-#define UT_HASH_IMPLEMENT_PRINT_STATS
-#endif
-
-		m_cnt = UT_NEW_ARRAY(boost::atomic_int64_t*, m_cnt_size,
+		m_cnt = UT_NEW_ARRAY(std::atomic<int64_t>*, m_cnt_size,
-			const size_t	s = sizeof(boost::atomic_int64_t);
+			const size_t	s = sizeof(std::atomic<int64_t>);
-			m_cnt[i] = new (mem) boost::atomic_int64_t;
+			m_cnt[i] = new (mem) std::atomic<int64_t>;
-			m_cnt[i]->store(0, boost::memory_order_relaxed);
+			m_cnt[i]->store(0, std::memory_order_relaxed);
-		/* Needed in order to be able to explicitly call the
-		destructor of boost::atomic_int64_t below. */
-		using namespace boost;
+		using namespace std;
-			m_cnt[i]->~atomic_int64_t();
+			m_cnt[i]->~atomic<int64_t>();
-					     sizeof(boost::atomic_int64_t));
+					     sizeof(std::atomic<int64_t>));
-		m_cnt[i]->fetch_add(1, boost::memory_order_relaxed);
+		m_cnt[i]->fetch_add(1, std::memory_order_relaxed);
-		m_cnt[i]->fetch_sub(1, boost::memory_order_relaxed);
+		m_cnt[i]->fetch_sub(1, std::memory_order_relaxed);
-			ret += m_cnt[i]->load(boost::memory_order_relaxed);
+			ret += m_cnt[i]->load(std::memory_order_relaxed);
-	boost::atomic_int64_t**	m_cnt;
+	std::atomic<int64_t>**	m_cnt;
-				boost::memory_order_relaxed)) {
+				std::memory_order_relaxed)) {
-		boost::atomic_thread_fence(boost::memory_order_acq_rel);
+		std::atomic_thread_fence(std::memory_order_acq_rel);
-		if (m_pending_free.load(boost::memory_order_acquire)) {
+		if (m_pending_free.load(std::memory_order_acquire)) {
-		boost::atomic_thread_fence(boost::memory_order_release);
+		std::atomic_thread_fence(std::memory_order_release);
-		boost::atomic_thread_fence(boost::memory_order_acq_rel);
+		std::atomic_thread_fence(std::memory_order_acq_rel);
-	boost::atomic_bool	m_pending_free;
+	std::atomic_bool	m_pending_free;
-	boost::atomic<next_t>	m_next;
+	std::atomic<next_t>	m_next;
-				boost::memory_order_relaxed);
+				std::memory_order_relaxed);
... (truncated)
```
