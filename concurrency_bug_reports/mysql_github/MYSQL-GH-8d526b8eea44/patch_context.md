# Patch Context: MYSQL-GH-8d526b8eea44

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8d526b8eea44df04091539432f0e2aab11c3a439

### Commit Message
```
[PATCH] Bug#32252425 data race in wait_timeout_set_

Problem
=======

ThreadSanitizer reports a data race on mysqlx_wait_timeout_set_

$ cmake -DWITH_TSAN=1
$ make
$ ctest -R routertest_component_

Change
======

- make mysqlx_wait_timeout_set_ atomic.

RB: 25624
---
 router/src/metadata_cache/src/gr_notifications_listener.cc | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `router/src/metadata_cache/src/gr_notifications_listener.cc`

**Changed lines:**
```diff
-  bool mysqlx_wait_timeout_set_{false};
+  std::atomic<bool> mysqlx_wait_timeout_set_{false};
```
