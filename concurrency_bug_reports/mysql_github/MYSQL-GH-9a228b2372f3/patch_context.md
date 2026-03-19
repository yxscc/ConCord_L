# Patch Context: MYSQL-GH-9a228b2372f3

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9a228b2372f38d0bfabd761a1c865737b61d5ddd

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

- move the server-address and client-address (that are exposed by the
  REST API) into the "Stats" structure that's properly protected with a
  mutex.
- removed client_id_ and server_id_ which duplicate the
  server-address/client-address of the 'stats' fields
- removed get_client_address() and get_server_address() in favour of
  just querying get_stats() once and getting all the fields to avoid
  extra mutex lock()-calls

Change-Id: Ic1e3133f7119146b9756100d1d243746c238d54d
---
 router/src/routing/src/classic_connect.cc     |  9 +++++++-
 .../src/routing/src/classic_connection_base.h |  9 +-------
 .../routing/src/classic_greeting_receiver.cc  |  2 +-
 router/src/routing/src/connection.cc          | 15 +++++++------
 router/src/routing/src/connection.h           | 21 ++++++++-----------
 .../src/routing/src/connection_container.cc   |  8 ++++---
 router/src/routing/src/connection_container.h |  9 ++++----
 router/src/routing/src/x_connection.h         | 12 +++--------
 8 files changed, 40 insertions(+), 45 deletions(-)
```

### File: `router/src/routing/src/classic_connect.cc`

**Changed lines:**
```diff
+        connection()->server_address(socket_splicer->server_conn().endpoint());
+
+  connection()->server_address(
+      connection()->socket_splicer()->server_conn().endpoint());
+
+
-              connection()->get_client_address().c_str(), msg.c_str());
+              connection()->socket_splicer()->client_conn().endpoint().c_str(),
+              msg.c_str());
```

### File: `router/src/routing/src/classic_connection_base.h`

**Changed lines:**
```diff
+    client_address(socket_splicer_->client_conn().endpoint());
-  std::string get_client_address() const override {
-    return socket_splicer()->client_conn().endpoint();
-  }
-
-  std::string get_server_address() const override {
-    return socket_splicer()->server_conn().endpoint();
-  }
-
```

### File: `router/src/routing/src/classic_greeting_receiver.cc`

**Changed lines:**
```diff
-               connection()->get_client_address().c_str(),
+               connection()->socket_splicer()->client_conn().endpoint().c_str(),
```

### File: `router/src/routing/src/connection.cc`

**Changed lines:**
```diff
-  const auto now = clock_type::now();
-  stats_([now](Stats &stats) { stats.connected_to_server = now; });
+  stats_([now = clock_type::now()](Stats &stats) {
+    stats.connected_to_server = now;
+  });
-  if (log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) {
-    log_debug("[%s] connected %s -> %s", context().get_name().c_str(),
-              get_client_address().c_str(), get_server_address().c_str());
-  }
+  if (!log_level_is_handled(mysql_harness::logging::LogLevel::kDebug)) return;
+
+  const auto stats = get_stats();
+
+  log_debug("[%s] connected %s -> %s", context().get_name().c_str(),
+            stats.client_address.c_str(), stats.server_address.c_str());
```

### File: `router/src/routing/src/connection.h`

**Changed lines:**
```diff
-  /**
-   * @brief Returns address of server to which connection is established.
-   *
-   * @return address of server
-   */
-  virtual std::string get_server_address() const = 0;
+  void server_address(const std::string &dest) {
+    stats_([&dest](Stats &stats) { stats.server_address = dest; });
+  }
-  /**
-   * @brief Returns address of client which connected to router
-   *
-   * @return address of client
-   */
-  virtual std::string get_client_address() const = 0;
+  void client_address(const std::string &dest) {
+    stats_([&dest](Stats &stats) { stats.client_address = dest; });
+  }
+    std::string client_address;
+    std::string server_address;
+
```

### File: `router/src/routing/src/connection_container.cc`

**Changed lines:**
```diff
-          const auto server_address = connection.first->get_server_address();
-          const auto client_address = connection.first->get_client_address();
+          auto stats = connection.first->get_stats();
+
+          const auto server_address = stats.server_address;
+          const auto client_address = stats.client_address;
-    const auto client_address = connection.first->get_client_address();
+    const auto client_address = connection.first->get_stats().client_address;
```

### File: `router/src/routing/src/connection_container.h`

**Changed lines:**
```diff
-    auto l =
+    connections_.for_each(
-              conn.second->get_client_address(),
-              conn.second->get_server_address(),
+              stats.client_address,
+              stats.server_address,
-        };
-    connections_.for_each(l);
+        });
```

### File: `router/src/routing/src/x_connection.h`

**Changed lines:**
```diff
-                                    std::make_unique<XProtocolState>()})} {}
+                                    std::make_unique<XProtocolState>()})} {
+    client_address(socket_splicer_->client_conn().endpoint());
+  }
-  std::string get_client_address() const override {
-    return socket_splicer()->client_conn().endpoint();
-  }
-
-  std::string get_server_address() const override {
-    return socket_splicer()->server_conn().endpoint();
-  }
-
```
