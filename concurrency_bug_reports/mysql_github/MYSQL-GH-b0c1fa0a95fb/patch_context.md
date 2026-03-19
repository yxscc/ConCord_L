# Patch Context: MYSQL-GH-b0c1fa0a95fb

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b0c1fa0a95fbeae06fa424ff4eb485d82d18588d

### Commit Message
```
[PATCH] Post fix Bug#31742798 - GROUP REPLICATION NOTIFICATION
 CRASHES X PLUGIN WHEN THERE IS NOT ACCEPTED CLIENT

Thread that enables synchronization points could be executed after
executing the test.

RB: 24995
Reviewed by: Grzegorz Szwarc <grzegorz.szwarc@oracle.com>
---
 mysql-test/suite/x/r/client_accepting.result  | 21 ++++++++++---------
 mysql-test/suite/x/t/client_accepting.test    | 21 ++++++++++---------
 plugin/x/ngs/src/client.cc                    |  5 +----
 .../components/test_emit_gr_notifications.cc  |  8 +++++++
 4 files changed, 31 insertions(+), 24 deletions(-)
```

### File: `mysql-test/suite/x/r/client_accepting.result`

**Changed lines:**
```diff
-# 1. Make a new X Connection (X2), and hang in after accepting.
-#    This prevents the session from being created.
-# 2. Simulate Group-Replication notification, while X2 is hanging
-#    without SQL Session. Observe crash on code without fix.
+# 1. Simulate Group-Replication notification (D1), and hang it
+#    before processing clients
+# 2. Make a new X Connection (X2), and hang in after accepting.
+#    This prevents the session from being created. Synchronization
+#    points are going to execute thread in order causin crash
-connecting...
-active session is now 'X2'
-
-#
-# I.2
-switched to session default
+#
+# I.2
+connecting...
+active session is now 'X2'
+
+switched to session default
```

### File: `mysql-test/suite/x/t/client_accepting.test`

**Changed lines:**
```diff
+-->echo # 1. Simulate Group-Replication notification (D1), and hang it
+-->echo #    before processing clients
+-->echo # 2. Make a new X Connection (X2), and hang in after accepting.
+-->echo #    This prevents the session from being created. Synchronization
+-->echo #    points are going to execute thread in order causin crash
-# This DEBUG point is going to hang next X Connection
+# This DEBUG point is going to hang next X Connection and notice-dispatch
-
-newsession X2	-;
+DO emit_member_role_change("VIEW-ID");
-# Go back to default session (this one is not blocked)
-setsession;
-DO emit_member_role_change("VIEW-ID");
+# Make a new session X2 that is going to execute in sync with D1
+newsession X2	-;
+# Go back to default session (this one is not blocked)
+setsession;
```

### File: `plugin/x/ngs/src/client.cc`

**Changed lines:**
```diff
-  DBUG_EXECUTE_IF("xsync_gr_notice_bug", {
-    XSYNC_POINT_ENABLE(
-        {"gr_notice_bug_client_accept", "gr_notice_bug_broker_dispatch"});
-  });
+
```

### File: `plugin/x/src/components/test_emit_gr_notifications.cc`

**Changed lines:**
```diff
+#include <my_dbug.h>
+
+#include "plugin/x/src/helper/multithread/xsync_point.h"
+  DBUG_EXECUTE_IF("xsync_gr_notice_bug", {
+    XSYNC_POINT_ENABLE(
+        {"gr_notice_bug_client_accept", "gr_notice_bug_broker_dispatch"});
+  });
+
```
