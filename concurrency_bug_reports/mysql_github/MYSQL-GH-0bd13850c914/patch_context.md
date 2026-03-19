# Patch Context: MYSQL-GH-0bd13850c914

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0bd13850c9145c2c0b40d6fc0e4a29b070c5e48f

### Commit Message
```
[PATCH] Bug#36635930 - Router crashes on mutex::try_lock() in
 http_server.so

Description
===========
The `http_server` plugin crashes with following callstack:
13  libc++.1.dylib                      0x000000019a52e72c std::__1::mutex::try_lock() + 0
14  http_server.so                      0x0000000105a10870 std::__1::unique_lock<....
15  http_server.so                      0x0000000105a107ac std::__1::unique_lock<....
16  http_server.so                      0x0000000105a2cc34 http::base::Connection<
                         net::tls::TlsStream<net::basic_stream_socket<net::ip::tcp>>::
                         on_net_send(std::__1::error_code const&, unsigned long) + 60

The behavior of http-plugin was changed recently to read and write simultaneously,
and the code that handless IO callback is not ready for that, any io-error tries
to close the connection (deletes the object) but the reference to the object
is keept in second IO callback.

Fix
===
Deallocate objects when both IO callbacks (read/write) ended.

Change-Id: I150b5e2c8901466679a7a898309457226b3cb9ea
---
 .../src/http/include/http/base/connection.h   | 43 ++++++++-----------
 .../include/http/base/connection_interface.h  |  1 +
 router/src/openssl/include/tls/tls_stream.h   |  4 ++
 3 files changed, 24 insertions(+), 24 deletions(-)
```

### File: `router/src/http/include/http/base/connection.h`

**Changed lines:**
```diff
-
+  void shutdown(bool) override {
+    socket_.shutdown(net::socket_base::shutdown_send);
+  }
+
+    reading_pending_ = true;
-              break;
-
+              reading_pending_ = false;
+              reading_pending_ = false;
-      stop_running();
-      processed_request_ = false;
-      output_pending_ = false;
-
-      return k_pending_closing;
+      return stop_running() ? k_pending_writing : k_pending_closing;
-      processed_request_ = false;
-      output_pending_ = false;
-      stop_running();
-      return k_pending_closing;
+      return stop_running() ? k_pending_writing : k_pending_closing;
-    if (!running_) return k_pending_closing;
-    if (suspend_) return k_pending_none;
-
-    if (processed_request_) {
-      if (!output_pending_) return k_pending_closing;
-      return k_pending_none;
+    if (!running_) {
+      return output_pending_ ? k_pending_writing : k_pending_closing;
+    if (suspend_) return k_pending_none;
+
-        processed_request_ = false;
-      processed_request_ = false;
-      return k_pending_closing;
+      return reading_pending_ ? k_pending_reading : k_pending_closing;
-    if (should_close) return k_pending_closing;
+    if (should_close) {
+      return reading_pending_ ? k_pending_reading : k_pending_closing;
+    }
-    processed_request_ = true;
+    //    processed_request_ = true;
-  std::atomic<bool> processed_request_{false};
+  std::atomic<bool> reading_pending_{false};
```

### File: `router/src/http/include/http/base/connection_interface.h`

**Changed lines:**
```diff
+  virtual void shutdown(bool send) = 0;
```

### File: `router/src/openssl/include/tls/tls_stream.h`

**Changed lines:**
```diff
+  auto shutdown(typename LowerLayer::shutdown_type sd) {
+    return lower_layer().shutdown(sd);
+  }
+
```
