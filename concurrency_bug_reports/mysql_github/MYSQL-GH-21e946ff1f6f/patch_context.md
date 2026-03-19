# Patch Context: MYSQL-GH-21e946ff1f6f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/21e946ff1f6f8993f2667c2314dac7fbb5b7773b

### Commit Message
```
[PATCH] Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes,
 left_side should be atomically set

Post-push fix for broken Clang build

ld.lld: error: undefined symbol: __atomic_store
>>> referenced by atomic:243 (/bin/../lib/gcc/x86_64-linux-gnu/9/../../../../include/c++/9/atomic:243)
buf0buf.cc.o:(std::atomic<btr_search_prefix_info_t>::store(btr_search_prefix_info_t, std::memory_order))
in archive ../storage/innobase/libinnobase.a

Note that the fix requires the package 'libatomic' or 'libatomic1'
or 'libatomic-static' (depending on Linux variant) to be installed.

Also fix -Wdeprecated-copy-with-user-provided-dtor in a unit test.

Change-Id: I9173bdc11d10f9af9981f99e8790633c62bebd58
(cherry picked from commit 2614274f1d742140d23cd471dad6abe47caff6ce)
---
 storage/innobase/CMakeLists.txt   | 55 ++++++++++++++++++++++++++++++-
 unittest/gunit/innodb/ut0new-t.cc |  3 +-
 2 files changed, 56 insertions(+), 2 deletions(-)
```

### File: `storage/innobase/CMakeLists.txt`

**Changed lines:**
```diff
+IF(LINUX AND MY_COMPILER_IS_CLANG)
+  # Clang needs library support for code like:
+  SET(ATOMIC_SOURCE_CODE
+   "
+  #include <atomic>
+  int main () {
+    struct A { char a [3]; } a = { { 'a', 'b', 'c' } };
+    std::atomic<A> aa;
+    aa.store (a);
+    return 0;
+  }"
+  )
+
+  # On some platforms (ubuntu) linking with -latomic is enough,
+  # we get a dependency
+  #   libatomic.so.1 => /lib/x86_64-linux-gnu/libatomic.so.1
+  # On other platforms (redhat) we need to look explicitly for
+  #   /lib64/libatomic.so.1
+  # Note that there is no libatomic.so symlink on either platform.
+  CHECK_CXX_SOURCE_COMPILES("${ATOMIC_SOURCE_CODE}" HAVE_BUILTIN_ATOMIC_LIB)
+  IF(NOT HAVE_BUILTIN_ATOMIC_LIB)
+    CMAKE_PUSH_CHECK_STATE()
+    SET(CMAKE_REQUIRED_LIBRARIES atomic)
+    CHECK_CXX_SOURCE_COMPILES("${ATOMIC_SOURCE_CODE}" HAVE_EXTERNAL_ATOMIC_LIB)
+    CMAKE_POP_CHECK_STATE()
+
+    IF(HAVE_EXTERNAL_ATOMIC_LIB)
+      SET(ATOMIC_LIBRARY -latomic)
+    ELSE()
+      # Assuming that libatomic.so.1 is in the same place as libc.so
+      FIND_LIBRARY(LIBC c)
+      GET_FILENAME_COMPONENT(SYSTEM_LIBRARY_DIR "${LIBC}" DIRECTORY)
+      FIND_FILE(ATOMIC_LIBRARY_FILE
+        NAMES libatomic.so.1 libatomic.so.1.2.0
+        PATHS ${SYSTEM_LIBRARY_DIR}
+        )
+      IF(ATOMIC_LIBRARY_FILE)
+        SET(ATOMIC_LIBRARY ${ATOMIC_LIBRARY_FILE})
+      ELSE()
+        MESSAGE(WARNING "Cannot find system atomic library. "
+        "You need to install the required package:\n"
+        "  Debian/Ubuntu:              apt install libatomic1\n"
+        "  RedHat/Fedora/Oracle Linux: yum install libatomic libatomic-static\n"
+        "  SuSE:                       zypper install libatomic\n"
+        )
+        MESSAGE(FATAL_ERROR "Clang requires -latomic on this platform.")
+      ENDIF()
+    ENDIF()
+  ENDIF()
+ENDIF()
... (truncated)
```

### File: `unittest/gunit/innodb/ut0new-t.cc`

**Changed lines:**
```diff
-  ~Pod_type() {}
+  Pod_type(const Pod_type &) = default;
+  ~Pod_type() = default;
```
