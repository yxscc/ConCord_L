# Patch Context: MYSQL-GH-2d7c61baef03

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2d7c61baef03f94d5a66ef35eae2fa23bbbb3d10

### Commit Message
```
[PATCH] Bug#37303055 MySQL Router crashes and restarts

TSAN reported a data race in the connection-pool when the async-idle
check tries to close a connection while the same connection is tried to
be taken from the connection pool by another thread.

Change
======

- Synchronize the async_idle() and unstash()/pop*() with a mutex.
- use a shared_ptr<> to keep the PooledConnection alive until all its
  users are finished: ConnectionPool, async_idle(), async_recv_message()

Change-Id: If0ea69c3743ef65c4ca850339ee034422bb31f95
---
 .../include/mysqlrouter/connection_pool.h     | 188 +++++---
 .../connection_pool/src/connection_pool.cc    | 114 +++--
 .../src/connection_pool/tests/CMakeLists.txt  |   8 +
 .../tests/test_connection_pool_concurrency.cc | 445 ++++++++++++++++++
 4 files changed, 644 insertions(+), 111 deletions(-)
 create mode 100644 router/src/connection_pool/tests/test_connection_pool_concurrency.cc
```

### File: `router/src/connection_pool/include/mysqlrouter/connection_pool.h`

**Changed lines:**
```diff
+#include <memory>
+#include <mutex>
-#include "mysql/harness/net_ts/internet.h"
-#include "mysqlrouter/classic_protocol_constants.h"
-#include "mysqlrouter/classic_protocol_message.h"
-/**
- * pooled connection.
- */
-class CONNECTION_POOL_EXPORT PooledConnectionBase {
- public:
-  /**
-   * set a remove-callback.
-   *
-   * used when the pooled connection wants to remove itself from the
-   * connection-pool.
-   */
-  void remover(std::function<void()> remover) { remover_ = std::move(remover); }
-
-  /**
-   * calls remove-callback.
-   */
-  void remove_me();
-
-  void reset();
-
- private:
-  std::function<void()> remover_;
-};
+// A pooled connection:
+//
+// - is owned by the ConnectionPool's "pool" or "stash"
+//   as a shared_ptr<PooledConnection>
+// - owns Connection
+// - async-waits for recv() or timeout() on the Connection's socket.
+//
+// When a connection is taken from the stash/pool,
+//
+// - the async-waits are canceled
+// - the connection is released from the PooledConnection and
+// - the PooledConnection is erased from the ConnectionPool
-class PooledConnection : public PooledConnectionBase {
+class PooledConnection {
-      : conn_{std::move(conn)}, idle_timer_(conn_.connection()->io_ctx()) {}
+      : conn_(std::move(conn)), idle_timer_(conn_.connection()->io_ctx()) {}
+  connection_type release() {
+    std::lock_guard lk(mtx());
+
+    pool_remover_ = nullptr;
+
+    return std::move(connection());
... (truncated)
```

### File: `router/src/connection_pool/src/connection_pool.cc`

**Changed lines:**
```diff
+#include <memory>
-#include "hexify.h"
-#include "mysql/harness/net_ts/impl/poll.h"
-#include "mysql/harness/net_ts/impl/socket.h"
-#include "mysql/harness/tls_error.h"
-void PooledConnectionBase::remove_me() {
-  // call the remove_ callback once.
-  if (remover_) std::exchange(remover_, nullptr)();
-}
-
-void PooledConnectionBase::reset() { remover_ = nullptr; }
-
+void ConnectionPool::remove_pooled_connection(
+    std::string ep,
+    std::shared_ptr<PooledConnection<ServerSideConnection>> pooled_conn) {
+  pool_([ep, pooled_conn = std::move(pooled_conn), this](auto &pool) {
+    auto conn = pooled_conn->release();
+    if (conn.is_open()) {
+      // move it to the async-closer.
+      async_close_connection(std::move(conn));
+    }
+
+    auto range = pool.equal_range(ep);
+    for (auto cur = range.first; cur != range.second; ++cur) {
+      if (cur->second == pooled_conn) {
+        pool.erase(cur);
+        break;
+      }
+    }
+  });
+}
+
+void ConnectionPool::remove_stashed_connection(
+    std::string ep,
+    std::shared_ptr<PooledConnection<ServerSideConnection>> pooled_conn) {
+  stash_([ep, pooled_conn = std::move(pooled_conn), this](auto &stash) {
+    auto conn = pooled_conn->release();
+
+    if (conn.is_open()) {
+      // move it to the async-closer.
+      async_close_connection(std::move(conn));
+    }
+
+    auto range = stash.equal_range(ep);
+    for (auto cur = range.first; cur != range.second; ++cur) {
+      if (cur->second.pooled_conn == pooled_conn) {
+        stash.erase(cur);
+        break;
+      }
+    }
... (truncated)
```

### File: `router/src/connection_pool/tests/CMakeLists.txt`

**Changed lines:**
```diff
+
+SET(TEST_MODULE "connection_pool")
+
+ADD_TEST_FILE(test_connection_pool_concurrency.cc
+  MODULE ${TEST_MODULE}
+  LIB_DEPENDS
+    connection_pool
+)
```

### File: `router/src/connection_pool/tests/test_connection_pool_concurrency.cc`

**Changed lines:**
```diff
+/*
+  Copyright (c) 2025, Oracle and/or its affiliates.
+
+  This program is free software; you can redistribute it and/or modify
+  it under the terms of the GNU General Public License, version 2.0,
+  as published by the Free Software Foundation.
+
+  This program is designed to work with certain software (including
+  but not limited to OpenSSL) that is licensed under separate terms,
+  as designated in a particular file or component or in included license
+  documentation.  The authors of MySQL hereby grant you an additional
+  permission to link the program and your derivative works with the
+  separately licensed software that they have either included with
+  the program or referenced in the documentation.
+
+  This program is distributed in the hope that it will be useful,
+  but WITHOUT ANY WARRANTY; without even the implied warranty of
+  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+  GNU General Public License for more details.
+
+  You should have received a copy of the GNU General Public License
+  along with this program; if not, write to the Free Software
+  Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
+*/
+
+#include "mysql/harness/net_ts/buffer.h"
+#include "mysql/harness/net_ts/internet.h"
+#include "mysql/harness/net_ts/io_context.h"
+#include "mysql/harness/net_ts/socket.h"
+#include "mysql/harness/net_ts/timer.h"
+#include "mysqlrouter/connection_pool.h"
+
+#include <gtest/gtest.h>
+
+#include <atomic>
+#include <chrono>
+#include <thread>
+
+#include "mysql/harness/net_ts/impl/poll.h"
+#include "mysql/harness/tls_context.h"
+#include "stdx_expected_no_error.h"
+
+#include "tcp_port_pool.h"
+
+namespace {
+
+TcpPortPool tcp_port_pool;
+
+stdx::expected<void, std::error_code> socket_is_alive(int native_handle) {
+  std::array<net::impl::poll::poll_fd, 1> fds{{{native_handle, POLLIN, 0}}};
... (truncated)
```
