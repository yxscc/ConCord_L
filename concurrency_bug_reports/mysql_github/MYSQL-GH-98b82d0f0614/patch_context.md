# Patch Context: MYSQL-GH-98b82d0f0614

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/98b82d0f0614b22031b03435755f5efa63ee37b0

### Commit Message
```
[PATCH] Bug#32252468 data race on dest_metadata_cache start_pos_

Problem
=======

ThreadSanitizer reports a data race when running
routertest_component_routing_connection.

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

protect access to start_pos_ data with a mutex.

RB: 25627
---
 router/src/routing/src/dest_metadata_cache.cc | 9 +++++++++
 router/src/routing/src/dest_metadata_cache.h  | 5 ++++-
 2 files changed, 13 insertions(+), 1 deletion(-)
```

### File: `router/src/routing/src/dest_metadata_cache.cc`

**Changed lines:**
```diff
+#include <mutex>
+void DestMetadataCacheGroup::advance(size_t n) {
+  std::lock_guard<std::mutex> lk(mutex_update_);
+
+  start_pos_ += n;
+}
+
+  std::lock_guard<std::mutex> lk(mutex_update_);
+
```

### File: `router/src/routing/src/dest_metadata_cache.h`

**Changed lines:**
```diff
-  void advance(size_t n) { start_pos_ += n; }
+  /**
+   * advance the current position in the destination by n.
+   */
+  void advance(size_t n);
```
