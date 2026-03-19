# Patch Context: MYSQL-GH-2cf50a6debc6

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2cf50a6debc6c4697c4fc6c93836b0ca2da55186

### Commit Message
```
[PATCH] Bug#32252442 data race on mock_servers wakeup socket

Problem
=======

ThreadSanitizer reports a data race on wakeup_sock_send_.send()

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- fix sending a shutdown signal to _all_ worker threads
- wrap wakeup_sock_send_ in a Monitor.

RB: 25625
---
 .../src/mock_server/src/mysql_server_mock.cc  | 68 ++++++++++++-------
 .../src/mock_server/src/mysql_server_mock.h   | 14 +++-
 2 files changed, 54 insertions(+), 28 deletions(-)
```

### File: `router/src/mock_server/src/mysql_server_mock.cc`

**Changed lines:**
```diff
+static constexpr const size_t kWorkerThreadCount{8};
+
-  for (size_t ndx = 0; ndx < 4; ndx++) {
-    // either the thread is blocked on a poll() or a mpmc-pop()
-    std::array<const char, 1> ping_byte = {'.'};
-    wakeup_sock_send_.send(net::buffer(ping_byte));
-  }
+  shared_([](auto &shared) {
+    for (size_t ndx = 0; ndx < kWorkerThreadCount; ndx++) {
+      // either the thread is blocked on a poll() or a mpmc-pop()
+      std::array<const char, 1> ping_byte = {'.'};
+      shared.wakeup_sock_send_.send(net::buffer(ping_byte));
+    }
+  });
-void MySQLServerMock::handle_connections(mysql_harness::PluginFuncEnv *env) {
-  log_info("Starting to handle connections on port: %d", bind_port_);
-
-  mysql_harness::WaitingMPMCQueue<Work> work_queue;
+using socket_pair_protocol =
+#if defined(_WIN32)
+    net::ip::tcp
+#else
+    local::stream_protocol
+#endif
+    ;
+stdx::expected<void, std::error_code> connect_pair(
+    net::io_context &io_ctx, socket_pair_protocol::socket &sock1,
+    socket_pair_protocol::socket &sock2) {
-  net::ip::tcp::socket sock2(io_ctx_);
-  auto sockpair_proto = net::ip::tcp::v4();
+  auto sockpair_proto = socket_pair_protocol::v4();
-    log_error("%s", pair_res.error().message().c_str());
-    return;
+    return pair_res.get_unexpected();
-  auto assign_res =
-      wakeup_sock_send_.assign(sockpair_proto, pair_res.value().first);
+  auto assign_res = sock1.assign(sockpair_proto, pair_res.value().first);
-    log_error("%s", assign_res.error().message().c_str());
-    return;
+    return assign_res.get_unexpected();
-    log_error("%s", assign_res.error().message().c_str());
-    return;
+    return assign_res.get_unexpected();
+
+  return {};
-  local::stream_protocol::socket sock2(io_ctx_);
-  auto pair_res = local::connect_pair(&io_ctx_, wakeup_sock_send_, sock2);
-  if (!pair_res) {
-    log_error("%s", pair_res.error().message().c_str());
+  return local::connect_pair(&io_ctx, sock1, sock2);
... (truncated)
```

### File: `router/src/mock_server/src/mysql_server_mock.h`

**Changed lines:**
```diff
+#include "mysql/harness/net_ts/io_context.h"
+#include "mysql/harness/stdx/monitor.h"
+
+  struct Shared {
+    Shared(net::io_context &io_ctx) : wakeup_sock_send_{io_ctx} {}
-  net::ip::tcp::socket
+    net::ip::tcp::socket
-  local::stream_protocol::socket
+    local::stream_protocol::socket
-      wakeup_sock_send_{io_ctx_};
+        wakeup_sock_send_;
+  };
+
+  Monitor<Shared> shared_{Shared{io_ctx_}};
```
