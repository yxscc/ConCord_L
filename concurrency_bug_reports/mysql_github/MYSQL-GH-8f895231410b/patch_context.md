# Patch Context: MYSQL-GH-8f895231410b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8f895231410b882cff51d72012d506140a5a1259

### Commit Message
```
[PATCH] Bug#36796808 scalability of HTTP request handling is limited

The http-request router doesn't scale to large number of parallel
requests. At 32 parallel connections handling GET requests to
/no-such-file, the requests per seconds is more or less the same as at
16 parallel connections (on a 128 core machine).

Running `perf` shows that a lot time is spent in the mutex of
HttpRequestRouter::find_route_handler().

Change
======

- changed the std::mutex around the request-handlers into a
  std::shared_mutex to allow parallel reads

Requests/s over parallel connections:

+----+----------+----------+-------+
|    | Before   | After    | Diff  |
+----+----------+----------+-------+
|  1 |  11483.5 |  11703.0 |   +2% |
|  2 |  23964.0 |  24591.0 |   +2% |
|  4 |  39662.5 |  41094.5 |   +3% |
|  8 |  72266.5 |  76064.0 |   +5% |
| 16 |  86481.0 | 148098.5 |  +72% |
| 32 |  98067.5 | 289619.0 | +195% |
| 64 | 102125.5 | 504629.0 | +394% |
+----+----------+----------+-------+

Change-Id: I1481d7700182c67e2a83d9408455b4980615d759
---
 router/src/http/src/http_request_router.cc | 16 ++++++++++------
 router/src/http/src/http_request_router.h  |  5 ++---
 2 files changed, 12 insertions(+), 9 deletions(-)
```

### File: `router/src/http/src/http_request_router.cc`

**Changed lines:**
```diff
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::unique_lock lock(route_mtx_);
+
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::unique_lock lock(route_mtx_);
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::unique_lock lock(route_mtx_);
+
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::unique_lock lock(route_mtx_);
+
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::unique_lock lock(route_mtx_);
+
-  std::lock_guard<std::mutex> lock(route_mtx_);
+  std::shared_lock lock(route_mtx_);
```

### File: `router/src/http/src/http_request_router.h`

**Changed lines:**
```diff
-#include <mutex>
+#include <shared_mutex>
- public:
-  std::mutex route_mtx_;
+  mutable std::shared_mutex route_mtx_;
```
