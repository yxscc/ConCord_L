# Patch Context: MYSQL-GH-f30b893d7ac5

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f30b893d7ac58aba33eb2d57c6bb07db2b45247a

### Commit Message
```
[PATCH] Bug#36275182: Thread pool deadlock seen when setting server
 offline mode

Problem: SET offline_mode=on could hang and make system unresponsive
Root cause: With many connections SET offline_mode could end up writing
so much to the TP notify descriptor that send() would block. If this
happens when the TP waiting_thread is waiting for a mutex held by SET
offline_mode a deadlock would result.

Solution: Add a flag which is set when the notify descriptor is written
to, and cleared by the waiting thread when it drains (reads all
available bytes) the notify descriptor. As long as the flag is set new
kill notifcations do not actually write to the notify descriptor. That
way the capacity of the notify descriptor is not exceeded.
Additional writes before the notify descriptor has been drained are
redundant since the waiting_thread iterates over
all connections in the thread group to identify those that are killed.

Increase the number of connections allowed by mysqltest, to be able to
create the required number of connections.

Change-Id: I8c84c0b9c9e5a4e2312fd6758e07eebc18e7c7a4
---
 client/mysqltest.cc               | 6 +++---
 mysql-test/include/not_mac_os.inc | 4 ++++
 2 files changed, 7 insertions(+), 3 deletions(-)
 create mode 100644 mysql-test/include/not_mac_os.inc
```

### File: `client/mysqltest.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2000, 2023, Oracle and/or its affiliates.
+/* Copyright (c) 2000, 2024, Oracle and/or its affiliates.
-#define DEFAULT_MAX_CONN       128
+#define DEFAULT_MAX_CONN       512
-   GET_INT, REQUIRED_ARG, 128, 8, 5120, 0, 0, 0},
+   GET_INT, REQUIRED_ARG, 512, 8, 5120, 0, 0, 0},
```

### File: `mysql-test/include/not_mac_os.inc`

**Changed lines:**
```diff
+if (`select convert(@@version_compile_os using latin1) RLIKE '^(osx|macos)' = 1`)
+{
+  skip Test requires 'not_mac_os';
+}
```
