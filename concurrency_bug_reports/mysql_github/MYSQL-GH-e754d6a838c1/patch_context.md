# Patch Context: MYSQL-GH-e754d6a838c1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e754d6a838c128becf7e26dcddca9bd94367696d

### Commit Message
```
[PATCH] Bug#31575027 data-race on g_reopen_thread

Problem
=======

g_reopen_thread is a global thread which watches for reopen requests for
the logfile. It waits for notifications from the SIGHUP signal handler.

The signal handler for SIGHUP is started before g_reopen_thread is
initialized.

TSAN reports a data-race on g_reopen_thread the signal-handler and
the initializing of g_reopen_thread.

Change
======

- add and check mutex around g_reopen_thread.

RB: 24735
---
 router/src/harness/src/loader.cc | 20 +++++++++++++++++---
 1 file changed, 17 insertions(+), 3 deletions(-)
```

### File: `router/src/harness/src/loader.cc`

**Changed lines:**
```diff
+#include <mutex>
+
+std::mutex g_reopen_thread_mtx;
+  std::lock_guard<std::mutex> lk(g_reopen_thread_mtx);
+
+  std::lock_guard<std::mutex> lk(g_reopen_thread_mtx);
+
+  std::lock_guard<std::mutex> lk(g_reopen_thread_mtx);
+
-      std::shared_ptr<void> exit_guard(
-          nullptr, [](void *) { g_reopen_thread = nullptr; });
+      std::shared_ptr<void> exit_guard(nullptr, [](void *) {
+        std::lock_guard<std::mutex> lk(g_reopen_thread_mtx);
+        g_reopen_thread = nullptr;
+      });
-      g_reopen_thread = &log_reopen_thread;
+      {
+        std::lock_guard<std::mutex> lk(g_reopen_thread_mtx);
+        g_reopen_thread = &log_reopen_thread;
+      }
```
