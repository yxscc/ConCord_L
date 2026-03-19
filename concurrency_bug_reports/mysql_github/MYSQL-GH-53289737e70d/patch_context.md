# Patch Context: MYSQL-GH-53289737e70d

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/53289737e70d2c2c05339b25ab5b8b3c33ee7f14

### Commit Message
```
[PATCH] Bug#37183999: UBSan error on
 Rpl_commit_order_queue_test.Simulate_mts

Description:
------------

The UBSan reports "load of value 16, which is not a valid
value for type 'bool'" error when running
|Rpl_commit_order_queue_test.Simulate_mts| test.

Analysis:
---------

The undefined behaviour identified by UBSan is caused by using
test()/test_and_set() methods on default constructed
std::atomic_flag object as in this case it has undeterminate
initial value (until C++20).

Fix:
----

Although it is possible to fix this issue and continue using
std::atomic_flag in the problematic unit test, there is no
strong reason to prefer it over std::atomic<bool> in that
place. Switching to std::atomic<bool> simplifies the test code
and improves readability.

As a result, all instances of std::atomic_flag have been
replaced with std::atomic<bool>, ensuring that code no longer
accesses uninitialized variables.

Additionally, the missing code formatting has been applied in a
couple of places, within the same test file.

Change-Id: I4ed03bb6633d61afb7a842f9ea37e7578c42e71a
---
 unittest/gunit/rpl_commit_order_queue-t.cc | 22 +++++++++++-----------
 1 file changed, 11 insertions(+), 11 deletions(-)
```

### File: `unittest/gunit/rpl_commit_order_queue-t.cc`

**Changed lines:**
```diff
-  std::array<std::atomic_flag, total_workers> context;
+  std::array<std::atomic<bool>, total_workers> context;
-    context[n_wrk].test_and_set();
+    context[n_wrk].store(true);
-              for (; context[worker_id]
-                         .test_and_set();) {  // Wait for coordinator to
-                                              // schedule the worker in
+              for (; context[worker_id].exchange(
+                       true);) {  // Wait for coordinator to
+                                  // schedule the worker in
-                context[next_worker].clear();  // Releases the next worker
+                context[next_worker].store(false);  // Releases the next worker
-              context[worker_id].test_and_set();
+              context[worker_id].store(true);
-              for (; context[worker_id].test_and_set();) {  // Wait for previous
+              for (; context[worker_id].exchange(true);) {  // Wait for previous
-            context[sib].clear();              // Release all waiting workers
+            context[sib].store(false);         // Release all waiting workers
-      scheduled.push(w);   // Schedule the worker
-      context[w].clear();  // Signal the worker
+      scheduled.push(w);        // Schedule the worker
+      context[w].store(false);  // Signal the worker
```
