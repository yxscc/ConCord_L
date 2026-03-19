# Patch Context: MYSQL-GH-de009cb0030b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/de009cb0030bbda07161b820bb85ec38a5309531

### Commit Message
```
[PATCH] Bug#31024814 data race in signal handler thread

Problem
-------

There is data-race around 'log_reopen_cond' which is

1. read by the signal-handler thread
2. destroyed when the main executable terminates

As the signal-handler thread is detached, it finishes
independently from the main exectuables and may read a
destroy object.

reported by thread-sanitizer (tsan).

Change
------

- make the signal-handler thread owned by the Loader
- terminate and join the signal-handler thread when Loader terminated
- block signals earlier in the Loader lifecycle

RB: 24065
---
 .../harness/include/mysql/harness/loader.h    |   4 +
 router/src/harness/src/loader.cc              | 115 +++++++++---------
 2 files changed, 64 insertions(+), 55 deletions(-)
```

### File: `router/src/harness/include/mysql/harness/loader.h`

**Changed lines:**
```diff
+  void spawn_signal_handler_thread();
+
+  std::thread signal_thread_;
+
```

### File: `router/src/harness/src/loader.cc`

**Changed lines:**
```diff
-static void start_and_detach_signal_handler_thread() {
-#ifdef USE_POSIX_SIGNALS
-  std::promise<void> signal_handler_thread_setup_done;
-
-  std::thread signal_thread([&signal_handler_thread_setup_done] {
-    mysql_harness::rename_thread("sig handler");
-
-    sigset_t ss;
-    sigemptyset(&ss);
-    sigaddset(&ss, SIGINT);
-    sigaddset(&ss, SIGTERM);
-    sigaddset(&ss, SIGHUP);
-
-    signal_handler_thread_setup_done.set_value();
-    int sig = 0;
-
-    while (true) {
-      if (0 == sigwait(&ss, &sig)) {
-        if (sig == SIGHUP) {
-          request_log_reopen();
-        } else {
-          harness_assert(sig == SIGINT || sig == SIGTERM);
-          request_application_shutdown();
-          return;
-        }
-      } else {
-        // man sigwait() says, it should only fail if we provided invalid
-        // signals.
-        harness_assert_this_should_not_execute();
-      }
-    }
-  });
-
-  // wait until the signal handler is setup
-  signal_handler_thread_setup_done.get_future().wait();
-
-  // let the signal handler thread be independent of the rest of the app
-  signal_thread.detach();
-#endif
-}
-
-Loader::~Loader() {}
+Loader::~Loader() {
+  if (signal_thread_.joinable()) {
+#ifdef USE_POSIX_SIGNALS
+    // as the signal thread is blocked on sigwait(), interrupt it with a SIGTERM
+    pthread_kill(signal_thread_.native_handle(), SIGTERM);
+#endif
+    signal_thread_.join();
+  }
... (truncated)
```
