# Patch Context: MYSQL-GH-38f741eeff89

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/38f741eeff896b0595fdb2de874e8edae38a4005

### Commit Message
```
[PATCH] Bug#37251508 REST API access to /routes/{name}/connections
 crashes

Accessing /routes/{name}/connections while a benchmark runs queries
through the Router sporadically leads to crashes.

The stacktrace shows:

- MysqlRoutingClassicConnectionBase::get_server_address()
- MySQLRouting::get_connections()
- MySQLRoutingAPI::get_connections()

Background
==========

With the help of TSAN the crash can be identified to:

- get_server_address() getting called while the
  connection->server_conn() gets assigned by another thread.
- assigning the server_conn() takes different mutex than
  get_server_address()

Change
======

- move the server-address and client-address (that are exposed by the REST
  API) into the "Stats" structure that's properly protected with a mutex.
- removed client_id_ and server_id_ which duplicate the
  server-address/client-address of the 'stats' fields
- removed get_client_address() and get_server_address() in favour of
  just querying get_stats() once and getting all the fields to avoid
  extra mutex lock()-calls

Change-Id: I40025e4bbf1a245595b0d6bc0fccb4d050c85445
---
 router/src/routing/src/classic_connect.cc     |  7 +++-
 .../src/routing/src/classic_connection_base.h | 12 ++-----
 .../routing/src/classic_greeting_receiver.cc  |  2 +-
 .../src/routing/src/classic_lazy_connect.cc   |  2 ++
 router/src/routing/src/connection.cc          | 35 ++++++++++---------
 router/src/routing/src/connection.h           | 21 ++++++++---
 .../src/routing/src/connection_container.cc   |  7 ++--
 router/src/routing/src/connection_container.h | 20 ++++-------
 router/src/routing/src/x_connection.cc        |  2 ++
 router/src/routing/src/x_connection.h         | 12 ++-----
 10 files changed, 63 insertions(+), 57 deletions(-)
```

### File: `router/src/routing/src/classic_connect.cc`

**Changed lines:**
```diff
+  connection()->server_address(connection()->server_conn().endpoint());
+
+  connection()->server_address(connection()->server_conn().endpoint());
+
+
-              connection()->get_client_address().c_str(), msg.c_str());
+              connection()->client_conn().endpoint().c_str(), msg.c_str());
```

### File: `router/src/routing/src/classic_connection_base.h`

**Changed lines:**
```diff
-        wait_for_my_writes_timeout_{context.wait_for_my_writes_timeout()} {}
+        wait_for_my_writes_timeout_{context.wait_for_my_writes_timeout()} {
+    client_address(client_conn_.connection()->endpoint());
+  }
-  std::string get_client_address() const override {
-    return client_conn().endpoint();
-  }
-
-  std::string get_server_address() const override {
-    return server_conn().endpoint();
-  }
-
```

### File: `router/src/routing/src/classic_greeting_receiver.cc`

**Changed lines:**
```diff
-               connection()->get_client_address().c_str(),
+               connection()->client_conn().endpoint().c_str(),
```

### File: `router/src/routing/src/classic_lazy_connect.cc`

**Changed lines:**
```diff
+          connection()->server_address(connection()->server_conn().endpoint());
+
```

### File: `router/src/routing/src/connection.cc`

**Changed lines:**
```diff
-  client_id_ = get_client_address();
-  const auto now = clock_type::now();
-  stats_([now](Stats &stats) { stats.connected_to_server = now; });
+  stats_([now = clock_type::now()](Stats &stats) {
+    stats.connected_to_server = now;
+  });
-  server_id_ = get_server_address();
+  if (!log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) return;
-  if (log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) {
-    log_debug("[%s] fd=%d connected %s -> %s", context().get_name().c_str(),
-              client_fd_, client_id_.c_str(), server_id_.c_str());
-  }
+  const auto stats = get_stats();
+
+  log_debug("[%s] fd=%d connected %s -> %s", context().get_name().c_str(),
+            client_fd_, stats.client_address.c_str(),
+            stats.server_address.c_str());
-  auto log_id = [](const std::string &id) -> std::string {
-    return id.empty() ? "(not connected)" : id;
+  if (!log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) return;
+
+  auto log_id = [](const std::string &id) -> const char * {
+    return id.empty() ? "(not connected)" : id.c_str();
-  if (log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) {
-    log_debug("[%s] fd=%d %s -> %s: connection closed (up: %zub; down: %zub)",
-              this->context().get_name().c_str(), client_fd_,
-              log_id(client_id_).c_str(), log_id(server_id_).c_str(),
-              this->get_bytes_up(), this->get_bytes_down());
-  }
+  const auto stats = get_stats();
+
+  log_debug("[%s] fd=%d %s -> %s: connection closed (up: %zub; down: %zub)",
+            this->context().get_name().c_str(), client_fd_,
+            log_id(stats.client_address), log_id(stats.server_address),
+            stats.bytes_up, stats.bytes_down);
```

### File: `router/src/routing/src/connection.h`

**Changed lines:**
```diff
-  virtual std::string get_server_address() const = 0;
+  std::string get_server_address() const {
+    return stats_([](const Stats &stats) { return stats.server_address; });
+  }
+
+  void server_address(const std::string &dest) {
+    return stats_([&dest](Stats &stats) { stats.server_address = dest; });
+  }
-  virtual std::string get_client_address() const = 0;
+  std::string get_client_address() const {
+    return stats_([](const Stats &stats) { return stats.client_address; });
+  }
+
+  void client_address(const std::string &dest) {
+    return stats_([&dest](Stats &stats) { stats.client_address = dest; });
+  }
+    std::string client_address;
+    std::string server_address;
+
-  std::string client_id_;
-  std::string server_id_;
```

### File: `router/src/routing/src/connection_container.cc`

**Changed lines:**
```diff
-        const auto server_address = conn->get_server_address();
-        const auto client_address = conn->get_client_address();
+        auto stats = conn->get_stats();
-                 client_address.c_str(), server_address.c_str());
+                 stats.client_address.c_str(), stats.server_address.c_str());
-    const auto client_address = connection.first->get_client_address();
+    const auto client_address = connection.first->get_stats().client_address;
```

### File: `router/src/routing/src/connection_container.h`

**Changed lines:**
```diff
-    auto l =
+    connections_.for_each(
-          connection_datas.push_back({
-              conn.second->get_client_address(),
-              conn.second->get_server_address(),
-              stats.bytes_up,
-              stats.bytes_down,
-              stats.started,
-              stats.connected_to_server,
-              stats.last_sent_to_server,
-              stats.last_received_from_server,
-          });
-        };
-    connections_.for_each(l);
+          connection_datas.emplace_back(
+              stats.client_address, stats.server_address, stats.bytes_up,
+              stats.bytes_down, stats.started, stats.connected_to_server,
+              stats.last_sent_to_server, stats.last_received_from_server);
+        });
+
```

### File: `router/src/routing/src/x_connection.cc`

**Changed lines:**
```diff
+  server_address(server_conn().endpoint());
+
```

### File: `router/src/routing/src/x_connection.h`

**Changed lines:**
```diff
-                     ServerSideConnection::protocol_state_type{}} {}
+                     ServerSideConnection::protocol_state_type{}} {
+    client_address(client_conn_.connection()->endpoint());
+  }
-  std::string get_client_address() const override {
-    return client_conn().endpoint();
-  }
-
-  std::string get_server_address() const override {
-    return server_conn().endpoint();
-  }
-
```
