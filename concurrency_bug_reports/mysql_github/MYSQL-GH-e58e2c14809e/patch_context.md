# Patch Context: MYSQL-GH-e58e2c14809e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e58e2c14809ebb7ed380037b7cab352a9b0338c3

### Commit Message
```
[PATCH] Bug#32252395 data race in instance_name()

Problem
=======

ThreadSanitizier reported a data race on "MetadataCacheAPI::inst_name_"

Change
======

- protect access to inst_name with a Monitor

RB: 25622
---
 .../metadata_cache/include/mysqlrouter/metadata_cache.h  | 8 ++++++--
 router/src/metadata_cache/src/cache_api.cc               | 9 +++++++--
 2 files changed, 13 insertions(+), 4 deletions(-)
```

### File: `router/src/metadata_cache/include/mysqlrouter/metadata_cache.h`

**Changed lines:**
```diff
+#include "mysql/harness/stdx/monitor.h"
-  std::string inst_name_;
+  struct InstData {
+    std::string name;
+  };
+  Monitor<InstData> inst_{{}};
-  MetadataCacheAPI() {}
+  MetadataCacheAPI() = default;
```

### File: `router/src/metadata_cache/src/cache_api.cc`

**Changed lines:**
```diff
-std::string MetadataCacheAPI::instance_name() const { return inst_name_; }
+std::string MetadataCacheAPI::instance_name() const {
+  // read by rest_api
+  return inst_([](auto &inst) { return inst.name; });
+}
+
-  inst_name_ = inst_name;
+  // set by metadata_cache_plugin's start()
+  return inst_([&inst_name](auto &inst) { inst.name = inst_name; });
```
