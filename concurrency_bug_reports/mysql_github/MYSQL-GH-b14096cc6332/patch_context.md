# Patch Context: MYSQL-GH-b14096cc6332

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b14096cc6332795a3f02e1f4c6f96fdc09c438c3

### Commit Message
```
[PATCH] Bug #33601434   InnoDB: AHI-related fields n_fields, n_bytes,
 left_side should be atomically set [post-push fix]

Removed CMake changes for using libatomic library.
Fixed the InnoDB to not use mis-aligned atomic.

Change-Id: Ia869106e152111cc2f6972503faf117e9336de7f
---
 storage/innobase/CMakeLists.txt    | 55 +-----------------------------
 storage/innobase/include/buf0buf.h |  5 +--
 2 files changed, 4 insertions(+), 56 deletions(-)
```

### File: `storage/innobase/CMakeLists.txt`

**Changed lines:**
```diff
-IF(LINUX AND MY_COMPILER_IS_CLANG)
-  # Clang needs library support for code like:
-  SET(ATOMIC_SOURCE_CODE
-   "
-  #include <atomic>
-  int main () {
-    struct A { char a [3]; } a = { { 'a', 'b', 'c' } };
-    std::atomic<A> aa;
-    aa.store (a);
-    return 0;
-  }"
-  )
-
-  # On some platforms (ubuntu) linking with -latomic is enough,
-  # we get a dependency
-  #   libatomic.so.1 => /lib/x86_64-linux-gnu/libatomic.so.1
-  # On other platforms (redhat) we need to look explicitly for
-  #   /lib64/libatomic.so.1
-  # Note that there is no libatomic.so symlink on either platform.
-  CHECK_CXX_SOURCE_COMPILES("${ATOMIC_SOURCE_CODE}" HAVE_BUILTIN_ATOMIC_LIB)
-  IF(NOT HAVE_BUILTIN_ATOMIC_LIB)
-    CMAKE_PUSH_CHECK_STATE()
-    SET(CMAKE_REQUIRED_LIBRARIES atomic)
-    CHECK_CXX_SOURCE_COMPILES("${ATOMIC_SOURCE_CODE}" HAVE_EXTERNAL_ATOMIC_LIB)
-    CMAKE_POP_CHECK_STATE()
-
-    IF(HAVE_EXTERNAL_ATOMIC_LIB)
-      SET(ATOMIC_LIBRARY -latomic)
-    ELSE()
-      # Assuming that libatomic.so.1 is in the same place as libc.so
-      FIND_LIBRARY(LIBC c)
-      GET_FILENAME_COMPONENT(SYSTEM_LIBRARY_DIR "${LIBC}" DIRECTORY)
-      FIND_FILE(ATOMIC_LIBRARY_FILE
-        NAMES libatomic.so.1 libatomic.so.1.2.0
-        PATHS ${SYSTEM_LIBRARY_DIR}
-        )
-      IF(ATOMIC_LIBRARY_FILE)
-        SET(ATOMIC_LIBRARY ${ATOMIC_LIBRARY_FILE})
-      ELSE()
-        MESSAGE(WARNING "Cannot find system atomic library. "
-        "You need to install the required package:\n"
-        "  Debian/Ubuntu:              apt install libatomic1\n"
-        "  RedHat/Fedora/Oracle Linux: yum install libatomic libatomic-static\n"
-        "  SuSE:                       zypper install libatomic\n"
-        )
-        MESSAGE(FATAL_ERROR "Clang requires -latomic on this platform.")
-      ENDIF()
-    ENDIF()
-  ENDIF()
-ENDIF()
... (truncated)
```

### File: `storage/innobase/include/buf0buf.h`

**Changed lines:**
```diff
-considered in hash index subsystem. */
-struct btr_search_prefix_info_t {
+considered in hash index subsystem. It is meant for using as a single 64bit
+atomic value, thus it needs to be aligned properly. */
+struct alignas(alignof(uint64_t)) btr_search_prefix_info_t {
```
