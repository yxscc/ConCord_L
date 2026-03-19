# Patch Context: MYSQL-GH-b500859ec778

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b500859ec778ba315517723250b69993b606bcf4

### Commit Message
```
[PATCH] Fix atomics on >= Solaris 10. There is no
 atomic_add_ulong_nv(), use atomic_add_long_nv() for both increment and
 decrement and for ulint and lint.

---
 storage/innobase/include/os0sync.h | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
```

### File: `storage/innobase/include/os0sync.h`

**Changed lines:**
```diff
-# define os_atomic_increment_lint(ptr, amount) \
-	atomic_add_long_nv((ulong_t*) ptr, amount)
-
-	atomic_add_ulong_nv(ptr, amount)
+	atomic_add_long_nv(ptr, amount)
+
+# define os_atomic_increment_lint(ptr, amount) \
+	os_atomic_increment_ulint((ulong_t*) ptr, amount)
-	atomic_dec_long_nv(ptr, amount)
+	os_atomic_increment_ulint((ulong_t*) ptr, -(amount))
-	atomic_dec_ulong_nv(ptr, amount)
+	os_atomic_increment_ulint(ptr, -(amount))
```
