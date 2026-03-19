# Patch Context: MYSQL-GH-924dbff24f09

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/924dbff24f095b9acbaff2d7e576868a359eef7b

### Commit Message
```
[PATCH] Bug #31696241: MAIN.MYSQLPUMP FAILS WITH SEGMENTATION FAULT
 RB#25303

A stabilization fix to make sure the concurrently accessed structures
are operated within a lock.
Also added a new code to the accepted error codes.
---
 .../dump/thread_specific_connection_provider.cc  | 16 +++++++++++-----
 mysql-test/t/mysqlpump.test                      |  2 +-
 2 files changed, 12 insertions(+), 6 deletions(-)
```

### File: `client/dump/thread_specific_connection_provider.cc`

**Changed lines:**
```diff
-  Copyright (c) 2015, 2018, Oracle and/or its affiliates. All rights reserved.
+  Copyright (c) 2015, 2020, Oracle and/or its affiliates.
-    std::lock_guard<std::mutex> lock(mu);
-    m_runners[std::this_thread::get_id()] = runner;
+    {
+      std::lock_guard<std::mutex> lock(mu);
+      assert(m_runners[std::this_thread::get_id()] == nullptr);
+      m_runners[std::this_thread::get_id()] = runner;
+    }
-  for (const auto &id_and_runner : m_runners) {
-    delete id_and_runner.second;
+  {
+    std::lock_guard<std::mutex> lock(mu);
+    for (const auto &id_and_runner : m_runners) {
+      delete id_and_runner.second;
+    }
```

### File: `mysql-test/t/mysqlpump.test`

**Changed lines:**
```diff
+--error 23, 42, 169, 1449, -1073741819
```
