# Patch Context: MYSQL-GH-383e5edfd733

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/383e5edfd7337f571f55305ac3a712fe60951219

### Commit Message
```
[PATCH] Bug#29622664 WITH_LOCK_ORDER DOES NOT BUILD, AS FLEX IS
 COMMENTED IN CMAKE

Currently, the WITH_LOCK_ORDER build is broken,
as some flex generated code is not invoked from the makefile.

Removing flex from the makefile was done as a temporary work around,
to allow to build the MySQL code base without flex installed,
as requiring flex even when not building WITH_LOCK_ORDER was too intrusive.

This fix is a rework on the makefile, around flex and bison,
related to the LOCK_ORDER feature, to have a permanent, less intrusive solution.

In particular:
- When building WITH_LOCK_ORDER, the flex tool must be available
- When building without LOCK_ORDER, the flex tool is *not* required.

In addition, the following changes are implemented:
- the cmake/flex.cmake file is abandoned, replaced by FindFLEX in CMake
- For sql/debug_lo_parser.yy, FindBISON is used instead of
  cmake/bison.cmake.
  Note that other existing uses of bison (SQL parser, hints parser)
  are unchanged.
- The LOCK_ORDER scanner (debug_lo_scanner.cc) and parser
  (debug_lo_parser.cc) are not included in the 'make dist' target.

LOCK_ORDER is considered a maintainer tool,
typically used when building from source,
and building it requires extra tooling like flex.

Also fix several compiler warnings:
 - Clang: missing 'override' attribution of misc virtual functions.
 - OsX: wrong printf format %ld for thread id arguments
 - 32bit build: wrong printf format %ld for size_t arguments

Change-Id: I152b444eb96082d9ec1b2ed1bfb7469dbcb69337
(cherry picked from commit 59e888a27eb7a3eea8de4e4490d5a3cbd0966678)
---
 CMakeLists.txt           |  19 +++---
 cmake/flex.cmake         |  88 -------------------------
 cmake/make_dist.cmake.in |  43 ++----------
 sql/CMakeLists.txt       | 139 ++++++++++++++++-----------------------
 sql/debug_lock_order.cc  |  89 +++++++++++++------------
 5 files changed, 121 insertions(+), 257 deletions(-)
 delete mode 100644 cmake/flex.cmake
```

### File: `CMakeLists.txt`

**Changed lines:**
```diff
-OPTION(WITH_LOCK_ORDER "Use lock order" OFF)
-
-EXECUTE_PROCESS(
-  COMMAND ${CMAKE_COMMAND} -E make_directory lock_order
-  WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
-)
-
-       "Report error if the LDAP authentication plugin cannot be built." OFF)
+  "Report error if the LDAP authentication plugin cannot be built." OFF)
+
+OPTION(WITH_LOCK_ORDER
+  "Build the lock order mutex instrumentation code." OFF)
+
+IF(WITH_LOCK_ORDER)
+  EXECUTE_PROCESS(
+    COMMAND ${CMAKE_COMMAND} -E make_directory lock_order
+    WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
+    )
+ENDIF()
```

### File: `cmake/flex.cmake`

**Changed lines:**
```diff
-# Copyright (c) 2018, 2019, Oracle and/or its affiliates. All rights reserved.
-# 
-# This program is free software; you can redistribute it and/or modify
-# it under the terms of the GNU General Public License, version 2.0,
-# as published by the Free Software Foundation.
-#
-# This program is also distributed with certain software (including
-# but not limited to OpenSSL) that is licensed under separate terms,
-# as designated in a particular file or component or in included license
-# documentation.  The authors of MySQL hereby grant you an additional
-# permission to link the program and your derivative works with the
-# separately licensed software that they have included with MySQL.
-#
-# This program is distributed in the hope that it will be useful,
-# but WITHOUT ANY WARRANTY; without even the implied warranty of
-# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
-# GNU General Public License, version 2.0, for more details.
-#
-# You should have received a copy of the GNU General Public License
-# along with this program; if not, write to the Free Software
-# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA 
-
-# File flex.cmake, adapted from bison.cmake
-# Tested with Flex 2.5.37
-
-FIND_PROGRAM(FLEX_EXECUTABLE flex DOC "path to the flex executable")
-MARK_AS_ADVANCED(FLEX_EXECUTABLE "")
-
-IF(NOT FLEX_EXECUTABLE)
-  MESSAGE(WARNING "Flex executable not found in PATH")
-ELSEIF(FLEX_EXECUTABLE AND NOT FLEX_USABLE)
-  # Check version as well
-  EXEC_PROGRAM(${FLEX_EXECUTABLE} ARGS --version OUTPUT_VARIABLE FLEX_VERSION_STR)
-   # Get first line in case it's multiline
-   STRING(REGEX REPLACE "([^\n]+).*" "\\1" FIRST_LINE "${FLEX_VERSION_STR}")
-   # get version information
-   STRING(REGEX REPLACE ".* ([0-9]+)\\.([0-9]+)" "\\1" FLEX_VERSION_MAJOR "${FIRST_LINE}")
-   STRING(REGEX REPLACE ".* ([0-9]+)\\.([0-9]+)" "\\2" FLEX_VERSION_MINOR "${FIRST_LINE}")
-   IF (FLEX_VERSION_MAJOR LESS 2)
-     MESSAGE(WARNING "Flex version is old. please update to version 2")
-   ELSE()
-     SET(FLEX_USABLE 1 CACHE INTERNAL "Flex version 2 or higher")
-   ENDIF()
-ENDIF()
-
-
-# Handle out-of-source build from source package with possibly broken 
-# flex. Copy flex output from source to build directory, if not already
-# there
-MACRO(COPY_FLEX_OUTPUT input_cc input_h output_cc output_h)
... (truncated)
```

### File: `cmake/make_dist.cmake.in`

**Changed lines:**
```diff
-    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_parser.cc
-       ${CMAKE_BINARY_DIR}/debug_lo_parser.cc COPYONLY)
-    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_parser.h
-       ${CMAKE_BINARY_DIR}/debug_lo_parser.h COPYONLY)
-    #
-##    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.cc
-##       ${CMAKE_BINARY_DIR}/debug_lo_scanner.cc COPYONLY)
-##    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.h
-##       ${CMAKE_BINARY_DIR}/debug_lo_scanner.h COPYONLY)
-    # make clean
-    EXECUTE_PROCESS(
-      COMMAND ${CMAKE_MAKE_PROGRAM} clean
-      WORKING_DIRECTORY ${CMAKE_BINARY_DIR}
-    )
+      # make clean
+      EXECUTE_PROCESS(
+        COMMAND ${CMAKE_MAKE_PROGRAM} clean
+        WORKING_DIRECTORY ${CMAKE_BINARY_DIR}
+        )
-    #
-    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/debug_lo_parser.cc
-       ${CMAKE_BINARY_DIR}/sql/debug_lo_parser.cc COPYONLY)
-    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/debug_lo_parser.h
-       ${CMAKE_BINARY_DIR}/sql/debug_lo_parser.h COPYONLY)
-    FILE(REMOVE ${CMAKE_BINARY_DIR}/debug_lo_parser.cc)
-    FILE(REMOVE ${CMAKE_BINARY_DIR}/debug_lo_parser.h)
-    #
-##    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/debug_lo_scanner.cc
-##       ${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.cc COPYONLY)
-##    CONFIGURE_FILE(${CMAKE_BINARY_DIR}/debug_lo_scanner.h
-##       ${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.h COPYONLY)
-##    FILE(REMOVE ${CMAKE_BINARY_DIR}/debug_lo_scanner.cc)
-##    FILE(REMOVE ${CMAKE_BINARY_DIR}/debug_lo_scanner.h)
-#
-CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_parser.h
-   ${PACKAGE_DIR}/sql/debug_lo_parser.h COPYONLY)
-CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_parser.cc
-   ${PACKAGE_DIR}/sql/debug_lo_parser.cc COPYONLY)
-#
-## CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.h
-##    ${PACKAGE_DIR}/sql/debug_lo_scanner.h COPYONLY)
-## CONFIGURE_FILE(${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.cc
-##    ${PACKAGE_DIR}/sql/debug_lo_scanner.cc COPYONLY)
```

### File: `sql/CMakeLists.txt`

**Changed lines:**
```diff
-SET(GEN_LOCK_ORDER_SOURCES
-  ${CMAKE_CURRENT_BINARY_DIR}/debug_lo_parser.h
-  ${CMAKE_CURRENT_BINARY_DIR}/debug_lo_parser.cc
-##  ${CMAKE_CURRENT_BINARY_DIR}/debug_lo_scanner.h
-##  ${CMAKE_CURRENT_BINARY_DIR}/debug_lo_scanner.cc
-)
-                            ${GEN_LOCK_ORDER_SOURCES}
+# BISON_TARGET(<Name> <YaccInput> <CodeOutput>
+#              [COMPILE_FLAGS <flags>]
+#              [DEFINES_FILE <file>]
+#              [VERBOSE <file>]
+#              )
+# FLEX_TARGET(Name FlexInput FlexOutput
+#             [COMPILE_FLAGS <string>]
+#             [DEFINES_FILE <string>]
+#             )
+# The Name argument is just an alias.
+# Both macros will ADD_CUSTOM_COMMAND, with WORKING_DIRECTORY current src.
+
+  FIND_PACKAGE(BISON REQUIRED)
+  FIND_PACKAGE(FLEX REQUIRED)
+
+  BISON_TARGET(debug_lo_parser
+    debug_lo_parser.yy
+    ${CMAKE_BINARY_DIR}/sql/debug_lo_parser.cc
+    COMPILE_FLAGS "--name-prefix=LOCK_ORDER_"
+    DEFINES_FILE ${CMAKE_BINARY_DIR}/sql/debug_lo_parser.h
+    )
+  FLEX_TARGET(debug_lo_scanner
+    debug_lo_scanner.ll
+    ${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.cc
+    COMPILE_FLAGS "--prefix=LOCK_ORDER_"
+    DEFINES_FILE ${CMAKE_BINARY_DIR}/sql/debug_lo_scanner.h
+    )
+  MESSAGE(STATUS "BISON outputs ${BISON_debug_lo_parser_OUTPUTS}")
+  MESSAGE(STATUS "FLEX outputs ${FLEX_debug_lo_scanner_OUTPUTS}")
+
+  # Some targets, for easier debugging.
+  ADD_CUSTOM_TARGET(GenBison_lo DEPENDS ${BISON_debug_lo_parser_OUTPUTS})
+  ADD_CUSTOM_TARGET(GenFlex_lo DEPENDS ${FLEX_debug_lo_scanner_OUTPUTS})
+
-    ${GEN_LOCK_ORDER_SOURCES}
-    debug_lock_order.h
-    debug_lo_misc.h
+    ${BISON_debug_lo_parser_OUTPUTS}
+    ${FLEX_debug_lo_scanner_OUTPUTS}
-  )
+    )
+
+  IF(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
... (truncated)
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-  virtual ~LO_mutex_class();
+  virtual ~LO_mutex_class() override;
-  ~LO_mutex_lock() {}
+  ~LO_mutex_lock() override {}
-  virtual ~LO_rwlock_class();
+  virtual ~LO_rwlock_class() override;
-  virtual unsigned int get_unified_key() const {
+  virtual unsigned int get_unified_key() const override {
-  virtual void add_to_graph(LO_graph *g) const = 0;
+  virtual void add_to_graph(LO_graph *g) const override = 0;
-  ~LO_rwlock_class_pr();
+  ~LO_rwlock_class_pr() override;
-  virtual const char *get_operation_name(PSI_rwlock_operation op) const;
+  virtual const char *get_operation_name(
+      PSI_rwlock_operation op) const override;
-  virtual void add_to_graph(LO_graph *g) const;
+  virtual void add_to_graph(LO_graph *g) const override;
-  virtual LO_rwlock *build_instance();
+  virtual LO_rwlock *build_instance() override;
-  ~LO_rwlock_class_rw();
+  ~LO_rwlock_class_rw() override;
-  virtual const char *get_operation_name(PSI_rwlock_operation op) const;
+  virtual const char *get_operation_name(
+      PSI_rwlock_operation op) const override;
-  virtual void add_to_graph(LO_graph *g) const;
+  virtual void add_to_graph(LO_graph *g) const override;
-  virtual LO_rwlock *build_instance();
+  virtual LO_rwlock *build_instance() override;
-  ~LO_rwlock_class_sx();
+  ~LO_rwlock_class_sx() override;
-  virtual const char *get_operation_name(PSI_rwlock_operation op) const;
+  virtual const char *get_operation_name(
+      PSI_rwlock_operation op) const override;
-  virtual void add_to_graph(LO_graph *g) const;
+  virtual void add_to_graph(LO_graph *g) const override;
-  virtual LO_rwlock *build_instance();
+  virtual LO_rwlock *build_instance() override;
-  ~LO_rwlock_lock() {}
+  virtual ~LO_rwlock_lock() override {}
-  virtual const char *get_class_name() const;
+  virtual const char *get_class_name() const override;
-  virtual ~LO_cond_class();
+  virtual ~LO_cond_class() override;
-  virtual unsigned int get_unified_key() const { return m_key + LO_COND_RANGE; }
+  virtual unsigned int get_unified_key() const override {
+    return m_key + LO_COND_RANGE;
+  }
-  virtual void add_to_graph(LO_graph *g) const;
+  virtual void add_to_graph(LO_graph *g) const override;
-  virtual const char *get_class_name() const;
... (truncated)
```
