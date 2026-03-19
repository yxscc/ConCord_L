# Patch Context: MYSQL-GH-89b1e3ed90ac

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/89b1e3ed90ac9221d6ed9fad1e78a675693a14c8

### Commit Message
```
[PATCH] WL#9185 MySQL Cluster support for new DD

Replace usage of ndbcluster_mutex with std::mutex for protecting
concurrent access to the unordered map in ndb_schema_objects

Change-Id: I9eb2e5c449524deb996c9c979a488f7f3476a174
---
 sql/ndb_schema_object.cc | 22 +++++++++++++---------
 1 file changed, 13 insertions(+), 9 deletions(-)
```

### File: `sql/ndb_schema_object.cc`

**Changed lines:**
```diff
+// Implements the functions defined in ndb_schema_object.h
+#include <mutex>
+
-extern mysql_mutex_t ndbcluster_mutex;
-
+  // Mutex protecting the unordered map
+  std::mutex m_lock;
-  mysql_mutex_lock(&ndbcluster_mutex);
+  std::lock_guard<std::mutex> lock_hash(ndb_schema_objects.m_lock);
+
-    //slock_bitmap is intially cleared due to 'ZEROFILL-malloc'
+    //slock_bitmap is initially cleared due to 'ZEROFILL-malloc'
-  mysql_mutex_unlock(&ndbcluster_mutex);
+
-  mysql_mutex_lock(&ndbcluster_mutex);
+  std::lock_guard<std::mutex> lock_hash(ndb_schema_objects.m_lock);
+
-  mysql_mutex_unlock(&ndbcluster_mutex);
-  mysql_mutex_lock(&ndbcluster_mutex);
+  std::lock_guard<std::mutex> lock_hash(ndb_schema_objects.m_lock);
+
-  mysql_mutex_unlock(&ndbcluster_mutex);
```
