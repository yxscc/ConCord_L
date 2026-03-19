# Patch Context: MYSQL-GH-9af5157e0b87

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9af5157e0b877633df057e1bef18cd3454dd5de9

### Commit Message
```
[PATCH] Bug#32252345 suppress std::ctype::narrow for TSAN

Problem
=======

Running router's tests with thread sanitizer reports a data race in
std::ctype::narrow when using libstdc++.

$ cmake -DWITH_TSAN=1
$ cmake --build .
$ ctest -R routertest_component_

Change
======

- suppress reports about data races in external libraries.

RB: 25619
---
 router/cmake/testing.cmake |  2 +-
 router/tsan.supp           | 32 ++++++++++++++++++++++++++++++++
 2 files changed, 33 insertions(+), 1 deletion(-)
 create mode 100644 router/tsan.supp
```

### File: `router/cmake/testing.cmake`

**Changed lines:**
```diff
-      "${TEST_ENV_PREFIX};LD_LIBRARY_PATH=$ENV{LD_LIBRARY_PATH};DYLD_LIBRARY_PATH=$ENV{DYLD_LIBRARY_PATH};${TEST_ENVIRONMENT}")
+      "${TEST_ENV_PREFIX};LD_LIBRARY_PATH=$ENV{LD_LIBRARY_PATH};DYLD_LIBRARY_PATH=$ENV{DYLD_LIBRARY_PATH};TSAN_OPTIONS=suppressions=${CMAKE_SOURCE_DIR}/router/tsan.supp;${TEST_ENVIRONMENT}")
```

### File: `router/tsan.supp`

**Changed lines:**
```diff
+# Copyright (c) 2020, Oracle and/or its affiliates. All rights reserved.
+#
+# This program is free software; you can redistribute it and/or modify
+# it under the terms of the GNU General Public License, version 2.0,
+# as published by the Free Software Foundation.
+#
+# This program is also distributed with certain software (including
+# but not limited to OpenSSL) that is licensed under separate terms,
+# as designated in a particular file or component or in included license
+# documentation.  The authors of MySQL hereby grant you an additional
+# permission to link the program and your derivative works with the
+# separately licensed software that they have included with MySQL.
+#
+# This program is distributed in the hope that it will be useful,
+# but WITHOUT ANY WARRANTY; without even the implied warranty of
+# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+# GNU General Public License for more details.
+#
+# You should have received a copy of the GNU General Public License
+# along with this program; if not, write to the Free Software
+# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
+
+# suppressions for clang/gcc ThreadSanitizer
+#
+# it is used by router tests when build with:
+#
+# $ cmake -DWITH_TSAN=1
+
+# bug in libstdc++, triggered by using std::regex
+race:std::ctype<char>::narrow(char, char) const
+# Bug#32241896
+race:mysql_set_character_set_with_default_collation
```
