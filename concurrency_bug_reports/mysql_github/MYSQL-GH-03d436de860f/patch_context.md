# Patch Context: MYSQL-GH-03d436de860f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/03d436de860fedaa080b8a2275f26c8f6b2e467a

### Commit Message
```
[PATCH] Bug#31765608 ATOMIC_SWAP_32 NEVER USED FOR XCNG ON SOLARIS
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Replaced misspelled HAVE_ATOMIC_SWAP32 with HAVE_ATOMIC_SWAP_32.

Reviewed-by: Mikael Ronström <mikael.ronstrom@oracle.com>
---
 storage/ndb/cmake/os/WindowsCache.cmake | 4 ++--
 storage/ndb/include/ndb_config.h.in     | 4 ++--
 storage/ndb/ndb_configure.cmake         | 5 +++--
 3 files changed, 7 insertions(+), 6 deletions(-)
```

### File: `storage/ndb/cmake/os/WindowsCache.cmake`

**Changed lines:**
```diff
-# Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
+# Copyright (c) 2011, 2020, Oracle and/or its affiliates.
-SET(HAVE_ATOMIC_SWAP32 CACHE INTERNAL "")
+SET(HAVE_ATOMIC_SWAP_32 CACHE INTERNAL "")
```

### File: `storage/ndb/include/ndb_config.h.in`

**Changed lines:**
```diff
-   Copyright (c) 2010, 2019, Oracle and/or its affiliates. All rights reserved.
+   Copyright (c) 2010, 2020, Oracle and/or its affiliates.
-#cmakedefine HAVE_ATOMIC_SWAP32 1
+#cmakedefine HAVE_ATOMIC_SWAP_32 1
```

### File: `storage/ndb/ndb_configure.cmake`

**Changed lines:**
```diff
-# Copyright (c) 2010, 2019, Oracle and/or its affiliates. All rights reserved.
+# Copyright (c) 2010, 2020, Oracle and/or its affiliates.
-CHECK_FUNCTION_EXISTS(atomic_swap_32 HAVE_ATOMIC_SWAP32)
+CHECK_FUNCTION_EXISTS(atomic_swap_32 HAVE_ATOMIC_SWAP_32)
+CHECK_INCLUDE_FILES(atomic.h HAVE_ATOMIC_H)
```
