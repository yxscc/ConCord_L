# Patch Context: MYSQL-GH-20176c0d84a0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/20176c0d84a00e644991c31e2b03ba5809c41beb

### Commit Message
```
[PATCH] Bug#35384953 Lost connection at out-of-filedescriptors

When Router fails to create a socket due to "Too many open files"
when connecting to a backend it drops the connection without
returning an error to the client.

The debug log shows:

  ...:loop(): Too many open files.

Change
------

- handle error's when opening sockets gracefully and bubble up the error
  to the callers allowing them to send back an error to the client.
- fixed data-race between clearing the connection pool because of
  out-of-file-descriptors and taking connections out of the pool.

Change-Id: I2fa8514de618febc219aca36aae034baa3d87162
---
 .../connection_pool/include/mysqlrouter/connection_pool.h  | 4 ++++
 .../src/connection_pool/src/connection_pool_component.cc   | 6 +++++-
 router/src/routing/src/classic_connect.cc                  | 7 ++++++-
 3 files changed, 15 insertions(+), 2 deletions(-)
```

### File: `router/src/connection_pool/include/mysqlrouter/connection_pool.h`

**Changed lines:**
```diff
+  void clear() {
+    pool_([](auto &pool) { pool.clear(); });
+  }
+
```

### File: `router/src/connection_pool/src/connection_pool_component.cc`

**Changed lines:**
```diff
-void ConnectionPoolComponent::clear() { pools_.clear(); }
+void ConnectionPoolComponent::clear() {
+  for (auto &pool : pools_) {
+    pool.second->clear();
+  }
+}
```

### File: `router/src/routing/src/classic_connect.cc`

**Changed lines:**
```diff
-  if (!open_res) return open_res.get_unexpected();
+  if (!open_res) {
+    last_ec_ = open_res.error();
+
+    stage(Stage::NextEndpoint);
+    return Result::Again;
+  }
```
