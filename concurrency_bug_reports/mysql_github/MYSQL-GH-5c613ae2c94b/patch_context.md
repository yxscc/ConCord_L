# Patch Context: MYSQL-GH-5c613ae2c94b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/5c613ae2c94b67749e6706e562d7effa9539540b

### Commit Message
```
[PATCH] Bug#32252456 data race on rest_routing

Problem
=======

ThreadSanitizer reports a data race when running
routertest_component_rest_routing.

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- protect access to status data with a mutex.

RB: 25626
---
 router/src/routing/src/connection.h           | 82 +++++++++++++------
 router/src/routing/src/connection_container.h | 14 ++--
 2 files changed, 63 insertions(+), 33 deletions(-)
```

### File: `router/src/routing/src/connection.h`

**Changed lines:**
```diff
+#include "mysql/harness/stdx/monitor.h"
-      : context_(context),
-        remove_callback_(std::move(remove_callback)),
-        started_(std::chrono::system_clock::now()) {}
+      : context_(context), remove_callback_(std::move(remove_callback)) {}
-  std::size_t get_bytes_up() const { return bytes_up_; }
-  std::size_t get_bytes_down() const { return bytes_down_; }
+  std::size_t get_bytes_up() const {
+    return stats_([](const Stats &stats) { return stats.bytes_up; });
+  }
+
+  std::size_t get_bytes_down() const {
+    return stats_([](const Stats &stats) { return stats.bytes_down; });
+  }
+
+  using clock_type = std::chrono::system_clock;
+  using time_point_type = clock_type::time_point;
-  using time_point_type = std::chrono::time_point<std::chrono::system_clock>;
+  time_point_type get_started() const {
+    return stats_([](const Stats &stats) { return stats.started; });
+  }
+
+  time_point_type get_connected_to_server() const {
+    return stats_([](const Stats &stats) { return stats.connected_to_server; });
+  }
-  time_point_type get_started() const { return started_; }
-  time_point_type get_connected_to_server() const { return connected_server_; }
-    return last_sent_to_server_;
+    return stats_([](const Stats &stats) { return stats.last_sent_to_server; });
+
-    return last_received_from_server_;
+    return stats_(
+        [](const Stats &stats) { return stats.last_received_from_server; });
+  }
+
+  struct Stats {
+    std::size_t bytes_up{0};
+    std::size_t bytes_down{0};
+
+    time_point_type started{clock_type::now()};
+    time_point_type connected_to_server;
+    time_point_type last_sent_to_server;
+    time_point_type last_received_from_server;
+  };
+
+  Stats get_stats() const {
+    return stats_([](const Stats &stats) { return stats; });
-    last_sent_to_server_ = std::chrono::system_clock::now();
-    bytes_down_ += bytes;
+    const auto now = clock_type::now();
... (truncated)
```

### File: `router/src/routing/src/connection_container.h`

**Changed lines:**
```diff
+          const auto stats = conn.second->get_stats();
+
-              conn.second->get_bytes_up(),
-              conn.second->get_bytes_down(),
-              conn.second->get_started(),
-              conn.second->get_connected_to_server(),
-              conn.second->get_last_sent_to_server(),
-              conn.second->get_last_received_from_server(),
+              stats.bytes_up,
+              stats.bytes_down,
+              stats.started,
+              stats.connected_to_server,
+              stats.last_sent_to_server,
+              stats.last_received_from_server,
```
