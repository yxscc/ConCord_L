# Patch Context: MYSQL-GH-9413d6582f1c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9413d6582f1c84be78814e4d2f70bc32fed664ec

### Commit Message
```
[PATCH] Bug #34827945 FetchWholeTopologyConnections fails randomly

TSAN complains about the concurrent r/w access to the fetch_whole_topology_
boolean flag.
When this is addressed the test still sometimes fails because it does not
wait long enough for the call to fetch_whole_topology() to porpage before
doing the checks that rely on that.

This patch makes the fetch_whole_topology_ flag atomic.
It also fixes the test to wait long enough after the fetch_whole_topology()
call to cover worst timing cases.

Change-Id: I8c6d02624f5585abb865ad9b513a1d7c898d0b2b
---
 router/src/metadata_cache/src/cache_api.cc     | 2 ++
 router/src/metadata_cache/src/metadata_cache.h | 2 +-
 router/tests/component/test_clusterset.cc      | 4 ++--
 3 files changed, 5 insertions(+), 3 deletions(-)
```

### File: `router/src/metadata_cache/src/cache_api.cc`

**Changed lines:**
```diff
+  LOCK_METADATA_AND_CHECK_INITIALIZED();
+
```

### File: `router/src/metadata_cache/src/metadata_cache.h`

**Changed lines:**
```diff
-  bool fetch_whole_topology_{false};
+  std::atomic<bool> fetch_whole_topology_{false};
```

### File: `router/tests/component/test_clusterset.cc`

**Changed lines:**
```diff
-      clusterset_data_.clusters[0].nodes[0].http_port, 2));
+      clusterset_data_.clusters[0].nodes[0].http_port, 3));
-      clusterset_data_.clusters[0].nodes[0].http_port, 2));
+      clusterset_data_.clusters[0].nodes[0].http_port, 3));
```
