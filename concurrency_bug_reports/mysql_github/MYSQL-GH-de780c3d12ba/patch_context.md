# Patch Context: MYSQL-GH-de780c3d12ba

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/de780c3d12ba945e0db1508c17ad29faaaa6e822

### Commit Message
```
[PATCH] WL#9185 MySQL Cluster support for new DD

Replace usage of ndbcluster_mutex for protecting concurrent access
to "thd_gsl_participant" with std::mutex, releaving the overloaded
ndbcluster_mutex from protecting too many different variables.

Cleanup include files, remove unused

Fix spelling errors in comments

Change-Id: I196cabafb0941264a83414de32ef943ffa10bf23
---
 sql/ndb_global_schema_lock.cc | 47 ++++++++++++++++++-----------------
 1 file changed, 24 insertions(+), 23 deletions(-)
```

### File: `sql/ndb_global_schema_lock.cc`

**Changed lines:**
```diff
-   Copyright (c) 2011, 2017, Oracle and/or its affiliates. All rights reserved.
+   Copyright (c) 2011, 2018, Oracle and/or its affiliates. All rights reserved.
-#include <mysql/plugin.h>
+#include <mutex>
-#include "my_sys.h"               // my_sleep.h
+#include "mysql/plugin.h"
+#include "sql/mdl.h"
+#include "sql/ndb_table_guard.h"
-#include "storage/ndb/include/portlib/NdbTick.h"
-
-extern mysql_mutex_t ndbcluster_mutex;
-static const THD *thd_gsl_participant= NULL; 
+static class Ndb_thd_gsl_participant {
+  std::mutex m_mutex;
+  const THD *m_thd{nullptr};
+
+ public:
+  Ndb_thd_gsl_participant &operator=(const THD *thd) {
+    std::lock_guard<std::mutex> lock_thd(m_mutex);
+    m_thd = thd;
+    return *this;
+  }
+  bool operator!=(const THD *thd) {
+    std::lock_guard<std::mutex> lock_thd(m_mutex);
+    return m_thd != thd;
+  }
+} thd_gsl_participant;
-static void ndb_set_gsl_participant(const THD *thd)
+static void ndb_set_gsl_participant(THD* thd)
-  mysql_mutex_lock(&ndbcluster_mutex);
-  mysql_mutex_unlock(&ndbcluster_mutex);
-  mysql_mutex_lock(&ndbcluster_mutex);
-  const bool state= (thd_gsl_participant != NULL);
-  mysql_mutex_unlock(&ndbcluster_mutex);
-  return state;
+  return (thd_gsl_participant != nullptr);
-#include "sql/ndb_table_guard.h"
-  The function will retry infintely or until the THD is killed or a 
+  The function will retry infinitely or until the THD is killed or a
-     * Note: If we incorrectly assume a deadlock above, the calle
+     * Note: If we incorrectly assume a deadlock above, the caller
-
-// NOTE! 'thd_proc_info' is defined in myql/plugin.h but not implemented, only
-// a #define available in sql_class.h -> include sql_class.h until
-// bug#11844974 has been fixed. 
-#include "sql/sql_class.h" 
-
```
