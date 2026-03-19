# Patch Context: MYSQL-GH-6a1b48445392

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6a1b484453920ca71dc383f0625f62915c78315c

### Commit Message
```
[PATCH] Bug#28407294: TSAN: DATA RACE DURING XPLUGIN STARTUP

Fix two simple data races reported by Thread Sanitizer during
xplugin startup/shutdown. Two static non-atomic variables are
accessed by several threads. Change these to use std::atomic.

Change-Id: Ia7fdebc1b4ea91f9d724941e57be350be3bac5a8
---
 plugin/x/src/xpl_server.cc | 7 ++++---
 plugin/x/src/xpl_server.h  | 2 +-
 2 files changed, 5 insertions(+), 4 deletions(-)
```

### File: `plugin/x/src/xpl_server.cc`

**Changed lines:**
```diff
-    static int worker = 0;
-    snprintf(thread_name, sizeof(thread_name), "xpl_worker%i", worker++);
+    static std::atomic<int> worker{0};
+    int worker_num = worker++;
+    snprintf(thread_name, sizeof(thread_name), "xpl_worker%i", worker_num);
-bool xpl::Server::exiting = false;
+std::atomic<bool> xpl::Server::exiting{false};
```

### File: `plugin/x/src/xpl_server.h`

**Changed lines:**
```diff
-  static bool exiting;
+  static std::atomic<bool> exiting;
```
