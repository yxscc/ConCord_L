# Patch Context: MYSQL-GH-87f8195b899c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/87f8195b899c2d1d2658c252d4904d02e5de0c22

### Commit Message
```
[PATCH] Add a feature test HAVE_IB_GCC_ATOMIC_BUILTINS_64 for
 GCC-supported 64-bit built-in atomic memory access. GCC 4.3 does not support
 64-bit atomics on 32-bit x86. 4.4 and later do. The 64-bit atomics are needed
 in MONITOR_ATOMIC_INC, MONITOR_ATOMIC_DEC.

---
 storage/innobase/CMakeLists.txt       | 24 ++++++++++++++++++++++++
 storage/innobase/handler/ha_innodb.cc |  4 +++-
 storage/innobase/include/os0sync.h    | 17 +++++++++++++----
 storage/innobase/include/srv0mon.h    |  6 +++---
 storage/innobase/include/sync0sync.h  |  4 +++-
 storage/innobase/srv/srv0mon.cc       |  4 ++--
 6 files changed, 48 insertions(+), 11 deletions(-)
```

### File: `storage/innobase/CMakeLists.txt`

**Changed lines:**
```diff
+  CHECK_C_SOURCE_RUNS(
+  "#include<stdint.h>
+  int main()
+  {
+    int64_t	x,y,res;
+
+    x = 10;
+    y = 123;
+    res = __sync_sub_and_fetch(&y, x);
+    if (res != y || y != 113) {
+      return(1);
+    }
+    res = __sync_add_and_fetch(&y, x);
+    if (res != y || y != 123) {
+      return(1);
+    }
+    return(0);
+  }"
+  HAVE_IB_GCC_ATOMIC_BUILTINS_64
+  )
+IF(HAVE_IB_GCC_ATOMIC_BUILTINS_64)
+ ADD_DEFINITIONS(-DHAVE_IB_GCC_ATOMIC_BUILTINS_64=1)
+ENDIF()
+
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-	{&monitor_mutex_key, "monitor_mutex", 0},
+#ifndef HAVE_ATOMIC_BUILTINS_64
+	{&monitor_mutex_key, "monitor_mutex", 0},
+#endif /* !HAVE_ATOMIC_BUILTINS_64 */
```

### File: `storage/innobase/include/os0sync.h`

**Changed lines:**
```diff
-#define HAVE_ATOMIC_BUILTINS
+# define HAVE_ATOMIC_BUILTINS
+
+# ifdef HAVE_IB_GCC_ATOMIC_BUILTINS_64
+#  define HAVE_ATOMIC_BUILTINS_64
+# endif
-#define HAVE_ATOMIC_BUILTINS
+# define HAVE_ATOMIC_BUILTINS
+# define HAVE_ATOMIC_BUILTINS_64
-#include <atomic.h>
+# include <atomic.h>
-#define HAVE_ATOMIC_BUILTINS
+# define HAVE_ATOMIC_BUILTINS
+
+# ifndef _WIN32
+#  define HAVE_ATOMIC_BUILTINS_64
+# endif
```

### File: `storage/innobase/include/srv0mon.h`

**Changed lines:**
```diff
-#if defined HAVE_ATOMIC_BUILTINS && !defined _WIN32
+#if defined HAVE_ATOMIC_BUILTINS_64
-#else /* HAVE_ATOMIC_BUILTINS && !_WIN32 */
+#else /* HAVE_ATOMIC_BUILTINS_64 */
-#endif /* HAVE_ATOMIC_BUILTINS && !_WIN32 */
+#endif /* HAVE_ATOMIC_BUILTINS_64 */
```

### File: `storage/innobase/include/sync0sync.h`

**Changed lines:**
```diff
-extern mysql_pfs_key_t	monitor_mutex_key;
+#ifndef HAVE_ATOMIC_BUILTINS_64
+extern mysql_pfs_key_t	monitor_mutex_key;
+#endif /* !HAVE_ATOMIC_BUILTINS_64 */
```

### File: `storage/innobase/srv/srv0mon.cc`

**Changed lines:**
```diff
-#if !defined HAVE_ATOMIC_BUILTINS || defined _WIN32
+#ifndef HAVE_ATOMIC_BUILTINS_64
-#endif /* !HAVE_ATOMIC_BUILTINS || _WIN32 */
+#endif /* !HAVE_ATOMIC_BUILTINS_64 */
```
