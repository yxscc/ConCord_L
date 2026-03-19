# Patch Context: MYSQL-GH-3846b085521b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3846b085521bce8e4600d4860dc3f2ea5f2ceb2d

### Commit Message
```
[PATCH] Bug #21602056 : CONCURRENT FLUSH PRIVILEGES + REVOKE/GRANT
              CRASHES IN WILD_CASE_COMPARE!

Description:- Executing FLUSH PRIVILEGES and REVOKE/
GRANT concurrently crashes the server.

Analysis:- Concurrent FLUSH PRIVILEGES and REVOKE/GRANT
might trigger a small time frame in which REVOKE/GRANT
fetches the "acl_proxy_user" information as a part of
"acl_check_proxy_grant_access()". Meanwhile FLUSH PRIVILEGES
deletes the old acl structures as a part of "acl_reload()".
After which REVOKE/GRANT tries to access the hostname in
"wild_case_compare()" which leads to a crash because of the
invalid memory access.

Fix:- Mutex lock on "acl_cache" is acquired before fetching
"acl_proxy_user" information in
"acl_check_proxy_grant_access()".
---
 sql/sql_acl.cc | 8 ++++++++
 1 file changed, 8 insertions(+)
```

### File: `sql/sql_acl.cc`

**Changed lines:**
```diff
+#include "debug_sync.h"
+
+  DEBUG_SYNC(thd, "after_acl_reload");
+  mysql_mutex_lock(&acl_cache->lock);
+
+    DEBUG_SYNC(thd, "before_proxy_matches");
+      mysql_mutex_unlock(&acl_cache->lock);
+  mysql_mutex_unlock(&acl_cache->lock);
```
