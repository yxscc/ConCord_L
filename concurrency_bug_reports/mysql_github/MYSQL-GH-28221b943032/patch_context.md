# Patch Context: MYSQL-GH-28221b943032

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/28221b9430328295ee9d8b8e23680884baf56ce7

### Commit Message
```
[PATCH] Bug#32252406 data race in rest_metadata_cache

Problem
=======

ThreadSanitizer reports a data race on last_refresh_succeeded when
running the routertest_component_rest_metadata_cache.

Change
======

- protect access to the status information that's exposed to the
  rest_metadata_cache plugin with a Monitor

RB: 25623
---
 .../src/metadata_cache/src/metadata_cache.cc  | 57 ++++++++++++-------
 .../src/metadata_cache/src/metadata_cache.h   | 52 ++++++++++-------
 2 files changed, 67 insertions(+), 42 deletions(-)
```

### File: `router/src/metadata_cache/src/metadata_cache.cc`

**Changed lines:**
```diff
-  refresh_failed_++;
-  last_refresh_failed_ = std::chrono::system_clock::now();
+  stats_([](auto &stats) {
+    stats.refresh_failed++;
+    stats.last_refresh_failed = std::chrono::system_clock::now();
+  });
-  last_refresh_succeeded_ = std::chrono::system_clock::now();
-  last_metadata_server_host_ = metadata_server.host;
-  last_metadata_server_port_ = metadata_server.port;
-  refresh_succeeded_++;
+  stats_([&metadata_server](auto &stats) {
+    stats.last_refresh_succeeded = std::chrono::system_clock::now();
+    stats.last_metadata_server_host = metadata_server.host;
+    stats.last_metadata_server_port = metadata_server.port;
+    stats.refresh_succeeded++;
+  });
-  // negative TTL is treated as infinite
-  if (auth_cache_ttl_.count() >= 0 &&
-      last_credentials_update_ + auth_cache_ttl_ <
-          std::chrono::system_clock::now()) {
-    // auth cache expired
-    return {false, std::make_pair("", rapidjson::Document{})};
-  }
+  auto auth_cache_ttl = auth_cache_ttl_;
+
+  return rest_auth_([&user, auth_cache_ttl](auto &rest_auth)
+                        -> std::pair<
+                            bool, MetaData::auth_credentials_t::mapped_type> {
+    // negative TTL is treated as infinite
+    if (auth_cache_ttl.count() >= 0 &&
+        rest_auth.last_credentials_update_ + auth_cache_ttl <
+            std::chrono::system_clock::now()) {
+      // auth cache expired
+      return {false, std::make_pair("", rapidjson::Document{})};
+    }
-  auto pos = rest_auth_data_.find(user);
-  if (pos == std::end(rest_auth_data_))
-    return {false, std::make_pair("", rapidjson::Document{})};
+    auto pos = rest_auth.rest_auth_data_.find(user);
+    if (pos == std::end(rest_auth.rest_auth_data_))
+      return {false, std::make_pair("", rapidjson::Document{})};
-  auto &auth_data = pos->second;
-  rapidjson::Document temp_privileges;
-  temp_privileges.CopyFrom(auth_data.second, auth_data.second.GetAllocator());
-  return {true, std::make_pair(auth_data.first, std::move(temp_privileges))};
+    auto &auth_data = pos->second;
+    rapidjson::Document temp_privileges;
+    temp_privileges.CopyFrom(auth_data.second, auth_data.second.GetAllocator());
+    return {true, std::make_pair(auth_data.first, std::move(temp_privileges))};
+  });
... (truncated)
```

### File: `router/src/metadata_cache/src/metadata_cache.h`

**Changed lines:**
```diff
-#include "gr_notifications_listener.h"
-#include "metadata.h"
-#include "mysql_router_thread.h"
-#include "mysqlrouter/metadata_cache.h"
-
+#include "gr_notifications_listener.h"
+#include "metadata.h"
+#include "mysql/harness/stdx/monitor.h"
+#include "mysql_router_thread.h"
+#include "mysqlrouter/metadata_cache.h"
-    return {refresh_failed_,
-            refresh_succeeded_,
-            last_refresh_succeeded_,
-            last_refresh_failed_,
-            last_metadata_server_host_,
-            last_metadata_server_port_};
+    return stats_([](auto const &stats)
+                      -> metadata_cache::MetadataCacheAPIBase::RefreshStatus {
+      return {stats.refresh_failed,
+              stats.refresh_succeeded,
+              stats.last_refresh_succeeded,
+              stats.last_refresh_failed,
+              stats.last_metadata_server_host,
+              stats.last_metadata_server_port};
+    });
-  // Authentication data for the rest users
-  MetaData::auth_credentials_t rest_auth_data_;
+  struct RestAuthData {
+    // Authentication data for the rest users
+    MetaData::auth_credentials_t rest_auth_data_;
+
+    std::chrono::system_clock::time_point last_credentials_update_;
+  };
+
+  Monitor<RestAuthData> rest_auth_{{}};
-  std::chrono::system_clock::time_point last_refresh_failed_;
-  std::chrono::system_clock::time_point last_refresh_succeeded_;
-  uint64_t refresh_failed_{0};
-  uint64_t refresh_succeeded_{0};
-  std::chrono::system_clock::time_point last_credentials_update_;
+  struct Stats {
+    std::chrono::system_clock::time_point last_refresh_failed;
+    std::chrono::system_clock::time_point last_refresh_succeeded;
+    uint64_t refresh_failed{0};
+    uint64_t refresh_succeeded{0};
+
+    std::string last_metadata_server_host;
+    uint16_t last_metadata_server_port;
+  };
-  std::string last_metadata_server_host_;
... (truncated)
```
