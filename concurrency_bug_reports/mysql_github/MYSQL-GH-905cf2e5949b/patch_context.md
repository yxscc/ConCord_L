# Patch Context: MYSQL-GH-905cf2e5949b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/905cf2e5949b6acb3febbc3b419252034f2ec469

### Commit Message
```
[PATCH] Bug#34824642 data-race on disconnect

TSAN returns a data-race between disconnect() and socket-close().

disconnect() may be called from another thread, while socket-close() is
called from the io-thread the sockets io-ctx is owned by.

Change
------

- net::dispatch the socket-cancel to be executed in the io-ctx of the socket.
- wrap the connections in a shared-pointer to ensure that
  connection-object stays alive until net::dispatch() is finished even if
  the connection itself closed in the meantime.
- moved disconnect() into the .cc file.

Change-Id: I2133475d8e33839824ced150f9f7cf366e5144b6
---
 .../unreachable_destinations_quarantine.cc    | 10 +++--
 router/src/routing/src/classic_connection.cc  | 18 ++++++++
 router/src/routing/src/classic_connection.h   | 38 ++++++++++++-----
 .../src/routing/src/connection_container.cc   |  8 ++--
 router/src/routing/src/connection_container.h |  4 +-
 router/src/routing/src/mysql_routing.cc       |  4 +-
 router/src/routing/src/x_connection.cc        | 17 ++++++++
 router/src/routing/src/x_connection.h         | 42 ++++++++++++-------
 8 files changed, 105 insertions(+), 36 deletions(-)
```

### File: `router/src/destination_status/src/unreachable_destinations_quarantine.cc`

**Changed lines:**
```diff
-                    dest->server_sock_.cancel();
-                    dest->timer_.cancel();
+                    auto &io_ctx = dest->server_sock_.get_executor().context();
+
+                    net::dispatch(io_ctx, [dest]() {
+                      dest->server_sock_.cancel();
+                      dest->timer_.cancel();
+                    });
-}
+}
```

### File: `router/src/routing/src/classic_connection.cc`

**Changed lines:**
```diff
+void MysqlRoutingClassicConnection::disconnect() {
+  disconnect_request([this](auto &req) {
+    auto &io_ctx = socket_splicer()->client_conn().connection()->io_ctx();
+
+    if (io_ctx.stopped()) abort();
+
+    req = true;
+
+    // if disconnect is called from another thread,
+    //
+    // queue the cancel in the connections io-ctx to make it thread-safe.
+    net::dispatch(io_ctx, [this, self = shared_from_this()]() {
+      (void)socket_splicer()->client_conn().cancel();
+      (void)socket_splicer()->server_conn().cancel();
+    });
+  });
+}
+
```

### File: `router/src/routing/src/classic_connection.h`

**Changed lines:**
```diff
+#include "mysql/harness/net_ts/executor.h"
-class MysqlRoutingClassicConnection : public MySQLRoutingConnectionBase {
- public:
+class MysqlRoutingClassicConnection
+    : public MySQLRoutingConnectionBase,
+      public std::enable_shared_from_this<MysqlRoutingClassicConnection> {
+ private:
+  // constructor
+  //
+  // use ::create() instead.
+ public:
+  // create a new shared_ptr<ThisClass>
+  //
+  template <typename... Args>
+  [[nodiscard]] static std::shared_ptr<MysqlRoutingClassicConnection> create(
+      // clang-format off
+      Args &&... args) {
+    // clang-format on
+
+    // can't use make_unique<> here as the constructor is private.
+    return std::shared_ptr<MysqlRoutingClassicConnection>(
+        new MysqlRoutingClassicConnection(std::forward<Args>(args)...));
+  }
+
+  // get a shared-ptr that refers the same 'this'
+  std::shared_ptr<MysqlRoutingClassicConnection> getptr() {
+    return shared_from_this();
+  }
+
-  void disconnect() override {
-    disconnect_request([this](auto &req) {
-      (void)socket_splicer()->client_conn().cancel();
-      (void)socket_splicer()->server_conn().cancel();
-
-      req = true;
-    });
-  }
+  void disconnect() override;
```

### File: `router/src/routing/src/connection_container.cc`

**Changed lines:**
```diff
-    std::unique_ptr<MySQLRoutingConnectionBase> connection) {
+    std::shared_ptr<MySQLRoutingConnectionBase> connection) {
-      [&nodes, &number_of_disconnected_connections](
-          std::pair<MySQLRoutingConnectionBase *const,
-                    std::unique_ptr<MySQLRoutingConnectionBase>> &connection) {
+      [&nodes, &number_of_disconnected_connections](auto &connection) {
-      [](auto &connection) { connection.first->disconnect(); });
+      [](const auto &connection) { connection.first->disconnect(); });
```

### File: `router/src/routing/src/connection_container.h`

**Changed lines:**
```diff
-                 std::unique_ptr<MySQLRoutingConnectionBase>>
+                 std::shared_ptr<MySQLRoutingConnectionBase>>
-  void add_connection(std::unique_ptr<MySQLRoutingConnectionBase> connection);
+  void add_connection(std::shared_ptr<MySQLRoutingConnectionBase> connection);
```

### File: `router/src/routing/src/mysql_routing.cc`

**Changed lines:**
```diff
-      auto new_connection = std::make_unique<MysqlRoutingClassicConnection>(
+      auto new_connection = MysqlRoutingClassicConnection::create(
-      auto new_connection = std::make_unique<MysqlRoutingXConnection>(
+      auto new_connection = MysqlRoutingXConnection::create(
```

### File: `router/src/routing/src/x_connection.cc`

**Changed lines:**
```diff
+void MysqlRoutingXConnection::disconnect() {
+  disconnect_request([this](auto &req) {
+    auto &io_ctx = socket_splicer()->client_conn().connection()->io_ctx();
+
+    if (io_ctx.stopped()) abort();
+
+    req = true;
+
+    net::dispatch(io_ctx, [this, self = shared_from_this()]() {
+      (void)socket_splicer()->client_conn().cancel();
+      (void)socket_splicer()->server_conn().cancel();
+
+      connector().socket().cancel();
+    });
+  });
+}
+
```

### File: `router/src/routing/src/x_connection.h`

**Changed lines:**
```diff
-class MysqlRoutingXConnection : public MySQLRoutingConnectionBase {
- public:
-  using connector_type = Connector<std::unique_ptr<ConnectionBase>>;
-
+class MysqlRoutingXConnection
+    : public MySQLRoutingConnectionBase,
+      public std::enable_shared_from_this<MysqlRoutingXConnection> {
+ private:
+  // constructor
+  //
+  // use ::create() instead.
+ public:
+  using connector_type = Connector<std::unique_ptr<ConnectionBase>>;
+
+  // create a shared_ptr<ThisClass>
+  template <typename... Args>
+  [[nodiscard]] static std::shared_ptr<MysqlRoutingXConnection> create(
+      // clang-format off
+      Args &&... args) {
+    // clang-format on
+
+    // can't use make_unique<> here as the constructor is private.
+    return std::shared_ptr<MysqlRoutingXConnection>(
+        new MysqlRoutingXConnection(std::forward<Args>(args)...));
+  }
+
+  // get a shared-ptr that refers the same 'this'
+  std::shared_ptr<MysqlRoutingXConnection> getptr() {
+    return shared_from_this();
+  }
+
-  void disconnect() override {
-    disconnect_request([this](auto &req) {
-      (void)socket_splicer()->client_conn().cancel();
-      (void)socket_splicer()->server_conn().cancel();
-
-      connector().socket().cancel();
-
-      req = true;
-    });
-  }
+  void disconnect() override;
```
