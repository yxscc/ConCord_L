# Patch Context: MYSQL-GH-6b02f35f100b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6b02f35f100b263639d799806583679e9d655008

### Commit Message
```
[PATCH] WL#5526: Fix a compilation error on Solaris.

MONITOR_ATOMIC_DEC(): Use os_atomic_decrement_uint64() instead of
os_atomic_decrement_ulint().

os_atomic_decrement_uint64(): Define like os_atomic_increment_uint64().
---
 storage/innobase/include/os0sync.h | 11 +++++++++++
 storage/innobase/include/srv0mon.h |  2 +-
 2 files changed, 12 insertions(+), 1 deletion(-)
```

### File: `storage/innobase/include/os0sync.h`

**Changed lines:**
```diff
+# define os_atomic_decrement_uint64(ptr, amount) \
+	os_atomic_decrement(ptr, amount)
+
+# define os_atomic_decrement_uint64(ptr, amount) \
+	os_atomic_increment_uint64(ptr, -(amount))
+
+# define os_atomic_decrement_uint64(ptr, amount)		\
+	((ib_uint64_t) (InterlockedExchangeAdd64(		\
+				(ib_int64_t*) ptr,		\
+				-(ib_int64_t) amount) - amount))
+
```

### File: `storage/innobase/include/srv0mon.h`

**Changed lines:**
```diff
-		value = os_atomic_decrement_ulint(			\
+		value = os_atomic_decrement_uint64(			\
```
