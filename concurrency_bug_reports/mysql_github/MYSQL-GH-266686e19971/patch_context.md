# Patch Context: MYSQL-GH-266686e19971

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/266686e199714ca64105dd6aeb1bd021e8adc778

### Commit Message
```
[PATCH] Bug#36931007 routertest_component_socket_close sporadically
 hangs

Running:

  $ routertest_component_socket_close --gtest_repeat=100

hangs sporadically in:

  FailToOpenROSocketAfterStartup.ROportTaken/*

Background
==========

Running the test in gdb shows that the test waits for the acceptor
thread to join() in the unlock():

  acceptor.close()

  // HANG: T1. worker doesn't join
  if (worker_.joinable()) worker_.join();

The .join() hangs as the acceptor-thread entered another accept()
that doesn't get interrupted.

Change
======

- added a tomb-stone "is_stopped_" which ensures that the acceptor
  thread doesn't enter another round in case it unlock() is called.
- moved the .close() of the acceptor after the .join() of the
  acceptor-thread to make it data-race-free
  (.close()/.native_handle()/.is_open())

Change-Id: I698b9b366d8e87aa42114473358e2be272ae9862
---
 router/tests/component/test_socket_close.cc | 32 +++++++++++++++------
 1 file changed, 24 insertions(+), 8 deletions(-)
```

### File: `router/tests/component/test_socket_close.cc`

**Changed lines:**
```diff
+#include "mysql/harness/stdx/monitor.h"
-using mysqlrouter::MySQLSession;
-using ::testing::PrintToString;
-    AcceptCompletor(AcceptorType &acceptor) : acceptor_(acceptor) {}
+    AcceptCompletor(AcceptorType &acceptor, Monitor<bool> &is_stopped)
+        : acceptor_(acceptor), is_stopped_(is_stopped) {}
-      if (ec == std::errc::operation_canceled) return;
+      if (ec) return;
-      // accept the next one.
-      acceptor_.async_accept(AcceptCompletor(acceptor_));
+      is_stopped_([&](bool stopped) {
+        if (stopped) return;
+
+        // accept the next one.
+        acceptor_.async_accept(AcceptCompletor(acceptor_, is_stopped_));
+      });
+
+    Monitor<bool> &is_stopped_;
-    acceptor_.close();  // stops the io-ctx too as there is no other user.
+    is_stopped_([this](bool &stopped) {
+      stopped = true;
+
+      // abort a currently running accept(), if there is one.
+      acceptor_.cancel();
+    });
+    // exits the io_ctx_.run() is as there is no other user.
+    acceptor_.close();
+
-      acceptor_.async_accept(AcceptCompletor(acceptor_));
+      acceptor_.async_accept(AcceptCompletor(acceptor_, is_stopped_));
+  Monitor<bool> is_stopped_{false};
+
```
