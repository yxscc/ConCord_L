# Patch Context: MYSQL-GH-bb4c662e0f14

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bb4c662e0f14654db0a57caa9e9b9e74981e3e33

### Commit Message
```
[PATCH] Bug#38052282 Profiling detected locks held for too long,
 unnecessary work performed

- Removed duplicate calls of endpoint->get_url(), which seems to be more
expensive than expected.
- Connections returned to the connection cache were being reset while the cache
mutex was held. The mutex is now released during the reset operation, since the
reset is an expensive operation involving round-trips to MySQL.

Change-Id: I0269ef7b55bb325b2002665de07345c862f912d5
---
 .../include/collector/cache_manager.h         | 41 +++++++++++++------
 .../database/query_rest_table_single_row.h    |  3 ++
 .../mrs/database/helper/object_checksum.cc    |  1 +
 .../mrs/database/query_rest_table_updater.cc  |  5 +++
 .../mrs/database/query_rest_table_updater.h   |  2 +
 .../handler/handler_db_object_table.cc        | 27 ++++++------
 6 files changed, 54 insertions(+), 25 deletions(-)
```

### File: `router/src/mysql_rest_service/include/collector/cache_manager.h`

**Changed lines:**
```diff
-      std::unique_lock<std::mutex> lock(object_container_mutex_);
-      if (objects_.size() < objects_limit_) {
-        if (callbacks_->object_before_cache(object.object_,
-                                            object.is_dirty())) {
+      bool maybe_returnable = false;
+      {
+        std::unique_lock lock(object_container_mutex_);
+        if (objects_.size() < objects_limit_) maybe_returnable = true;
+      }
+
+      if (maybe_returnable &&
+          callbacks_->object_before_cache(object.object_, object.is_dirty())) {
+        std::unique_lock lock(object_container_mutex_);
+        if (objects_.size() < objects_limit_) {
+  inline Object pop_one() {
+    std::unique_lock<std::mutex> lock(object_container_mutex_);
+    if (!objects_.empty()) {
+      auto result = std::move(objects_.front());
+      objects_.pop_front();
+
+      return result;
+    }
+    return Object();
+  }
+
-    {
-      std::unique_lock<std::mutex> lock(object_container_mutex_);
-      while (objects_.size()) {
-        auto result = std::move(objects_.front());
-        objects_.pop_front();
+    for (;;) {
+      Object result = pop_one();
+      if (!result) break;
-        if (callbacks_->object_retrived_from_cache(result)) {
-          return result;
-        }
-        callbacks_->object_remove(result);
+      if (callbacks_->object_retrived_from_cache(result)) {
+        return result;
+      callbacks_->object_remove(result);
+
```

### File: `router/src/mysql_rest_service/include/mrs/database/query_rest_table_single_row.h`

**Changed lines:**
```diff
+  static std::string make_short_response(const PrimaryKeyColumnValues &pk,
+                                         const std::string &response_gtid);
+
```

### File: `router/src/mysql_rest_service/src/mrs/database/helper/object_checksum.cc`

**Changed lines:**
```diff
+ *
```

### File: `router/src/mysql_rest_service/src/mrs/database/query_rest_table_updater.cc`

**Changed lines:**
```diff
+bool JsonMappingUpdater::has_references() const {
+  return view_->foreach_field<ForeignKeyReference, bool>(
+      [](const ForeignKeyReference &) { return true; });
+}
+
```

### File: `router/src/mysql_rest_service/src/mrs/database/query_rest_table_updater.h`

**Changed lines:**
```diff
+  bool has_references() const;
+
```

### File: `router/src/mysql_rest_service/src/mrs/endpoint/handler/handler_db_object_table.cc`

**Changed lines:**
```diff
-  auto pk = get_rest_pk_parameter(object, endpoint->get_url(),
-                                  ctxt->request->get_uri());
+  auto endpoint_url = endpoint->get_url();
+  auto pk =
+      get_rest_pk_parameter(object, endpoint_url, ctxt->request->get_uri());
-              endpoint->get_url().join(), is_default_limit, row_ownership,
+              endpoint_url.join(), is_default_limit, row_ownership,
-                           endpoint->get_url().join(), row_ownership,
+                           endpoint_url.join(), row_ownership,
+  auto endpoint_url = endpoint->get_url();
-      get_path_after_object_name(endpoint->get_url(), ctxt->request->get_uri());
+      get_path_after_object_name(endpoint_url, ctxt->request->get_uri());
+
-  auto last_path =
-      get_path_after_object_name(endpoint->get_url(), requests_uri);
+  auto endpoint_url = endpoint->get_url();
+  auto last_path = get_path_after_object_name(endpoint_url, requests_uri);
-    auto pk = get_rest_pk_parameter(object, endpoint->get_url(), requests_uri);
+    auto pk = get_rest_pk_parameter(object, endpoint_url, requests_uri);
+  auto endpoint_url = endpoint->get_url();
-  auto pk = get_rest_pk_parameter(object, endpoint->get_url(),
-                                  ctxt->request->get_uri());
+  auto pk =
+      get_rest_pk_parameter(object, endpoint_url, ctxt->request->get_uri());
-        endpoint->get_url().join(), row_ownership_info(ctxt, object), {}, true,
-        [&]() {
+        endpoint_url.join(), row_ownership_info(ctxt, object), {}, true, [&]() {
```
