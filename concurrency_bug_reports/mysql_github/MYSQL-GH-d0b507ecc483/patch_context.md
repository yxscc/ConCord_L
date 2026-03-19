# Patch Context: MYSQL-GH-d0b507ecc483

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d0b507ecc4836a71fe737cd6271280c366ea2185

### Commit Message
```
[PATCH] Test for EventLogger  - check multi thread safety  - run in
 mtr

---
 mysql-test/suite/ndb/t/test_debugger.test |  10 ++
 storage/ndb/test/ndbapi/CMakeLists.txt    |   6 +-
 storage/ndb/test/ndbapi/testDebugger.cpp  | 138 ++++++++++++++++++++++
 3 files changed, 152 insertions(+), 2 deletions(-)
 create mode 100644 mysql-test/suite/ndb/t/test_debugger.test
 create mode 100644 storage/ndb/test/ndbapi/testDebugger.cpp
```

### File: `mysql-test/suite/ndb/t/test_debugger.test`

**Changed lines:**
```diff
+--source include/have_ndb.inc
+
+# Test does not need to run with embedded
+# since mysqld/libmysqld is not involved
+--source include/not_embedded.inc
+
+let NDBAPITEST_NAME=testDebugger;
+let NDBAPITEST_ARGS=--stop-on-error;
+--source suite/ndb/include/run_ndbapitest.inc
+
```

### File: `storage/ndb/test/ndbapi/CMakeLists.txt`

**Changed lines:**
```diff
-# Copyright (c) 2008, 2010, Oracle and/or its affiliates. All rights reserved.
+# Copyright (c) 2008, 2013, Oracle and/or its affiliates. All rights reserved.
+ADD_EXECUTABLE(testDebugger testDebugger.cpp)
-  testAsynchMultiwait)
+  testAsynchMultiwait
+  testDebugger)
```

### File: `storage/ndb/test/ndbapi/testDebugger.cpp`

**Changed lines:**
```diff
+/*
+   Copyright (c) 2013, Oracle and/or its affiliates. All rights reserved.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License as published by
+   the Free Software Foundation; version 2 of the License.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA
+*/
+
+#include <NDBT.hpp>
+#include <NDBT_Test.hpp>
+#include <EventLogger.hpp>
+
+extern EventLogger* g_eventLogger;
+
+static
+Uint64
+subtract_two_values(Uint64 a, Uint64 b)
+{
+  Uint64 r;
+  if (b < a)
+    r = a - b;
+  else
+    r = b - a;
+  return r;
+}
+
+static
+const char*
+val2string(Uint32 a)
+{
+  const char *r;
+  switch (a) {
+  case 37:
+    r = "Moving the lawn";
+    break;
+  case 28:
+    r = "Cleaning junk";
+    break;
+  default:
+    r = NULL;
+    break;
... (truncated)
```
