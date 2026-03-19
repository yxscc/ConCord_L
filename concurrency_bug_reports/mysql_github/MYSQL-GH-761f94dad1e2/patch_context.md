# Patch Context: MYSQL-GH-761f94dad1e2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/761f94dad1e243b229752dd38dce4719cefa77ab

### Commit Message
```
[PATCH] Bug#32547741 - SYNCHRONIZATION ISSUE WHEN STARTING SOCKET IN
 DEST ROUND ROBIN

Issue
=====
In dest_round_robin.cc there is a start_router_socket_acceptor_callback()
call, but it is not guarded with a proper mutex.

Fix
===
Added lock before the call to the start_router_socket_acceptor_callback

RB: 26034
Reviewed by: Jan Kneschke <jan.kneschke@oracle.com>
---
 router/src/routing/src/dest_round_robin.cc | 11 +++++++----
 1 file changed, 7 insertions(+), 4 deletions(-)
```

### File: `router/src/routing/src/dest_round_robin.cc`

**Changed lines:**
```diff
-        if (q.size() < this->destinations().size() &&
-            this->start_router_socket_acceptor_callback_) {
-          start_socket_acceptor_res =
-              this->start_router_socket_acceptor_callback_();
+        if (q.size() < this->destinations().size()) {
+          std::lock_guard<std::mutex> lock(
+              socket_acceptor_handle_callbacks_mtx);
+          if (this->start_router_socket_acceptor_callback_) {
+            start_socket_acceptor_res =
+                this->start_router_socket_acceptor_callback_();
+          }
```
