# Patch Context: MYSQL-GH-f8060e293390

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f8060e29339020267b7d4e65c9a76844572afca6

### Commit Message
```
[PATCH] Bug#36658669 mysql_server_mock sporadically does not shutdown
 on SIGTERM

The mysql_server_mock sometimes doesn't shutdown when it receives a
SIGTERM.

Stacktraces show that the mock-server waits on:

  server_mock::MySQLServerMock::run () at mock_server/src/mysql_server_mock.cc:318

which is a condition-variable that waits for all connections to be
closed.

Background
==========

The hang appears as:

1. a connection is held open by the client
2. the SIGTERM leads to close_all_connections being called which calls
   cancel() on each connection, aborting any waiting IO, expecting that
   it leads to a connection close on each connection.

If the connection is _not_ waiting on IO, it does NOT notice the request
for shutdown and waits for the client to send something, while the
client waits for a shutdown of the mock-server. A deadlock.

Change
======

- add a is_terminated_(true) to track that a connection shall be closed
- check is_terminated_ before entering an async_read()

Change-Id: Idc0cb32fb5b0d67a42ac30644f4a80abbd4a2117
---
 .../mock_server/src/classic_mock_session.h    |  7 ++-
 router/src/mock_server/src/mock_session.h     |  2 +
 .../src/mock_server/src/mysql_server_mock.cc  |  7 ++-
 router/src/mock_server/src/protocol_base.cc   |  6 +++
 router/src/mock_server/src/statement_reader.h | 47 +++++++++++++------
 router/src/mock_server/src/x_mock_session.cc  |  5 +-
 router/src/mock_server/src/x_mock_session.h   |  5 +-
 7 files changed, 56 insertions(+), 23 deletions(-)
```

### File: `router/src/mock_server/src/classic_mock_session.h`

**Changed lines:**
```diff
-      MySQLClassicProtocol protocol,
+      ProtocolBase::socket_type client_sock,
+      ProtocolBase::endpoint_type client_ep, TlsServerContext &tls_server_ctx,
-        protocol_{std::move(protocol)},
+        protocol_{std::move(client_sock), client_ep, tls_server_ctx},
+  void terminate() override { protocol_.terminate(); }
+
```

### File: `router/src/mock_server/src/mock_session.h`

**Changed lines:**
```diff
+  virtual void terminate() = 0;
+
```

### File: `router/src/mock_server/src/mysql_server_mock.cc`

**Changed lines:**
```diff
-      conn->cancel();
+      conn->terminate();
-            MySQLClassicProtocol{std::move(client_sock), client_ep_,
-                                 tls_server_ctx_},
+            std::move(client_sock), client_ep_, tls_server_ctx_,
-            MySQLXProtocol{std::move(client_sock), client_ep_, tls_server_ctx_},
+            std::move(client_sock), client_ep_, tls_server_ctx_,
```

### File: `router/src/mock_server/src/protocol_base.cc`

**Changed lines:**
```diff
+void ProtocolBase::terminate() {
+  is_terminated_([](auto &val) { val = true; });
+
+  cancel();
+}
+
```

### File: `router/src/mock_server/src/statement_reader.h`

**Changed lines:**
```diff
+#include "mysql/harness/stdx/monitor.h"
-  ProtocolBase(ProtocolBase &&) = default;
+  ProtocolBase(ProtocolBase &&) = delete;
-  ProtocolBase &operator=(ProtocolBase &&rhs) {
-    client_socket_ = std::move(rhs.client_socket_);
-    ssl_ = std::move(rhs.ssl_);
-    tls_ctx_ = std::move(rhs.tls_ctx_);
-
-    return *this;
-  }
+  ProtocolBase &operator=(ProtocolBase &&rhs) = delete;
-    if (is_tls()) {
-      return async_receive_tls(std::forward<CompletionToken>(token));
-    } else {
-      return net::async_read(client_socket_, net::dynamic_buffer(recv_buffer_),
-                             std::forward<CompletionToken>(token));
-    }
+    is_terminated_([&](const bool killed) {
+      if (killed) {
+        net::async_completion<CompletionToken, void(std::error_code, size_t)>
+            init{token};
+
+        net::defer(client_socket_.get_executor(),
+                   [compl_handler = std::move(init.completion_handler)]() {
+                     compl_handler(
+                         make_error_code(std::errc::operation_canceled), 0);
+                   });
+      } else if (is_tls()) {
+        return async_receive_tls(std::forward<CompletionToken>(token));
+      } else {
+        return net::async_read(client_socket_,
+                               net::dynamic_buffer(recv_buffer_),
+                               std::forward<CompletionToken>(token));
+      }
+    });
+  /**
+   * terminate the current connection.
+   *
+   * sets is_terminated(true) and cancels the current operation.
+   *
+   * may be called from another thread.
+   */
+  void terminate();
+
+ private:
+  Monitor<bool> is_terminated_{false};
+
```

### File: `router/src/mock_server/src/x_mock_session.cc`

**Changed lines:**
```diff
-    MySQLXProtocol protocol,
+    ProtocolBase::socket_type client_sock,
+    ProtocolBase::endpoint_type client_ep, TlsServerContext &tls_server_ctx,
-      protocol_{std::move(protocol)},
+      protocol_{std::move(client_sock), client_ep, tls_server_ctx},
```

### File: `router/src/mock_server/src/x_mock_session.h`

**Changed lines:**
```diff
-      MySQLXProtocol protocol,
+      ProtocolBase::socket_type client_sock,
+      ProtocolBase::endpoint_type client_ep, TlsServerContext &tls_server_ctx,
+  void terminate() override { protocol_.terminate(); }
+
```
