# Patch Context: MYSQL-GH-10cd53bd8a0c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/10cd53bd8a0cd6cd8198fa68cea4c6d0c90d7c12

### Commit Message
```
[PATCH] BUG#28911989: LOCK_ORDER: GROUP_REPLICATION PLUGIN MISSING
 INSTRUMENTATION

Register instrumentation of hold transactions keys and
Group_member_info_manager::update_lock.
---
 mysql-test/suite/group_replication/r/gr_psi_keys.result   | 3 +++
 plugin/group_replication/include/member_info.h            | 6 +++++-
 plugin/group_replication/include/plugin_psi.h             | 1 +
 plugin/group_replication/src/member_info.cc               | 5 ++---
 plugin/group_replication/src/plugin_psi.cc                | 8 ++++++++
 .../group_replication/group_replication_member_info-t.cc  | 3 ++-
 6 files changed, 21 insertions(+), 5 deletions(-)
```

### File: `mysql-test/suite/group_replication/r/gr_psi_keys.result`

**Changed lines:**
```diff
+wait/synch/mutex/group_rpl/LOCK_primary_promotion_policy	YES	YES	singleton	0	NULL
+wait/synch/mutex/group_rpl/LOCK_group_member_info_manager_update_lock	YES	YES	singleton	0	NULL
+wait/synch/cond/group_rpl/COND_primary_promotion_policy	YES	YES	singleton	0	NULL
```

### File: `plugin/group_replication/include/member_info.h`

**Changed lines:**
```diff
+#include "plugin/group_replication/include/plugin_psi.h"
-  Group_member_info_manager(Group_member_info *local_member_info);
+  Group_member_info_manager(
+      Group_member_info *local_member_info,
+      PSI_mutex_key psi_mutex_key =
+          key_GR_LOCK_group_member_info_manager_update_lock);
```

### File: `plugin/group_replication/include/plugin_psi.h`

**Changed lines:**
```diff
+    key_GR_LOCK_group_member_info_manager_update_lock,
```

### File: `plugin/group_replication/src/member_info.cc`

**Changed lines:**
```diff
-#include "plugin/group_replication/include/plugin_psi.h"
-    Group_member_info *local_member_info) {
+    Group_member_info *local_member_info, PSI_mutex_key psi_mutex_key) {
-  mysql_mutex_init(PSI_NOT_INSTRUMENTED, &update_lock, MY_MUTEX_INIT_FAST);
+  mysql_mutex_init(psi_mutex_key, &update_lock, MY_MUTEX_INIT_FAST);
```

### File: `plugin/group_replication/src/plugin_psi.cc`

**Changed lines:**
```diff
+    key_GR_LOCK_group_member_info_manager_update_lock,
+    {&key_GR_LOCK_primary_promotion_policy, "LOCK_primary_promotion_policy",
+     PSI_FLAG_SINGLETON, 0, PSI_DOCUMENT_ME},
+    {&key_GR_LOCK_group_member_info_manager_update_lock,
+     "LOCK_group_member_info_manager_update_lock", PSI_FLAG_SINGLETON, 0,
+     PSI_DOCUMENT_ME},
+    {&key_GR_COND_primary_promotion_policy, "COND_primary_promotion_policy",
+     PSI_FLAG_SINGLETON, 0, PSI_DOCUMENT_ME},
```

### File: `unittest/gunit/group_replication/group_replication_member_info-t.cc`

**Changed lines:**
```diff
-    cluster_member_mgr = new Group_member_info_manager(local_node);
+    cluster_member_mgr =
+        new Group_member_info_manager(local_node, PSI_NOT_INSTRUMENTED);
```
