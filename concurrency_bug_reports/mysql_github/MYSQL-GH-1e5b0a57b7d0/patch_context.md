# Patch Context: MYSQL-GH-1e5b0a57b7d0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/1e5b0a57b7d058c99295b48b1e9cf7655658fb9e

### Commit Message
```
[PATCH] Use boost::atomic instead of os_atomic_t

And remove the home grown os_atomic_t which was created solely to mimic
C++11's std::atomic which boost::atomic does better.

WL#7170 InnoDB buffer estimates for tables and indexes
---
 storage/innobase/include/os0atomic.h         | 105 -------------------
 storage/innobase/include/ut0lock_free_hash.h |  51 ++++++---
 storage/innobase/innodb.cmake                |   5 +-
 3 files changed, 36 insertions(+), 125 deletions(-)
```

### File: `storage/innobase/include/os0atomic.h`

**Changed lines:**
```diff
-/** A class that mimics parts of C++11's std::atomic.
-This is implemented only for basic integer types and is used to show where
-in the code we rely on atomic load or store. Also it uses the same methods
-names as std::atomic, so that replacing it with std::atomic will be trivial
-once we compile InnoDB in C++11 mode. */
-template <typename T>
-class os_atomic_t {
-public:
-	/** Constructor.
-	@param[in]	data	initial value */
-	explicit
-	os_atomic_t(
-		T	data)
-	:
-	m_data(data)
-	{
-		switch (sizeof(T)) {
-		case 4:
-			/* m_data must be aligned on 4-byte boundary, otherwise
-			plain assignment and read will not be atomic. */
-			ut_a((reinterpret_cast<uintptr_t>(&m_data) & 3) == 0);
-			break;
-		case 8:
-			/* m_data must be aligned on 8-byte boundary, otherwise
-			plain assignment and read will not be atomic. */
-			ut_a((reinterpret_cast<uintptr_t>(&m_data) & 7) == 0);
-			break;
-		default:
-			/* This class does not support arbitrary types. */
-			ut_error;
-		}
-	}
-
-	/** Load (read) the value. */
-	T
-	load() const
-	{
-		/* Assume plain read is atomic for numeric types up to
-		8 bytes if the variable is aligned on 8-byte boundary even
-		on 32 bit CPUs and mimic std::memory_order_relaxed. */
-		return(m_data);
-	}
-
-	/** Store (write) the value.
-	@param[in]	desired	value to store */
-	void
-	store(
-		T	desired)
-	{
-		/* Assume plain assignment is atomic for numeric types up to
... (truncated)
```

### File: `storage/innobase/include/ut0lock_free_hash.h`

**Changed lines:**
```diff
+#define BOOST_ATOMIC_NO_LIB
+
+#include <boost/atomic.hpp>
+
-		if (m_next.load() != NULL) {
+		if (m_next.load(boost::memory_order_relaxed) != NULL) {
-	os_atomic_t<next_t>			m_next;
+	boost::atomic<next_t>			m_next;
-		return(tuple->m_val.load());
+		return(tuple->m_val.load(boost::memory_order_relaxed));
-		tuple->m_val.store(val);
+		tuple->m_val.store(val, boost::memory_order_relaxed);
-		tuple->m_key.store(DELETED);
+		tuple->m_key.store(DELETED, boost::memory_order_relaxed);
-			const int64_t	new_val = ++tuple->m_val;
-			ut_a(new_val != NOT_FOUND);
+			const int64_t	prev_val = tuple->m_val.fetch_add(1);
+			ut_a(prev_val + 1 != NOT_FOUND);
-			const int64_t	new_val = --tuple->m_val;
-			ut_a(new_val != NOT_FOUND);
+			const int64_t	prev_val = tuple->m_val.fetch_sub(1);
+			ut_a(prev_val - 1 != NOT_FOUND);
-		os_atomic_t<uint64_t>	m_key;
+		boost::atomic_uint64_t	m_key;
-		os_atomic_t<int64_t>	m_val;
+		boost::atomic_int64_t	m_val;
+
-			const uint64_t	cur_key = cur_tuple->m_key.load();
+
+			const uint64_t	cur_key = cur_tuple->m_key.load(
+				boost::memory_order_relaxed);
-		     cur_arr = cur_arr->m_next.load()) {
+		     cur_arr = cur_arr->m_next.load(
+			     boost::memory_order_relaxed)) {
+
-			const uint64_t	cur_key = cur_tuple->m_key.load();
+
+			const uint64_t	cur_key = cur_tuple->m_key.load(
+				boost::memory_order_relaxed);
-				if (cur_tuple->m_key.load() == key) {
+				if (cur_tuple->m_key.load(
+						boost::memory_order_relaxed)
+					== key) {
+
-		     cur_arr = cur_arr->m_next.load()) {
+		     cur_arr = cur_arr->m_next.load(
+			     boost::memory_order_relaxed)) {
-			if (cur_arr->m_next.load() == NULL) {
+			if (cur_arr->m_next.load(boost::memory_order_relaxed)
+			    == NULL) {
... (truncated)
```

### File: `storage/innobase/innodb.cmake`

**Changed lines:**
```diff
-# Include directories under innobase
-                    ${CMAKE_SOURCE_DIR}/libbinlogevents/include )
-
+		    ${CMAKE_SOURCE_DIR}/libbinlogevents/include
+		    ${BOOST_INCLUDE_DIR})
```
