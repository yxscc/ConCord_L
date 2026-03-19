# Patch Context: MYSQL-GH-6edae1fbed4a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6edae1fbed4a96e28cb93e83bda38d4ee225e07f

### Commit Message
```
[PATCH] Bug#28938810 LOCK_ORDER: X PLUGIN STARTUP AND AUDIT PLUGIN
 INSTALLATION DEADLOCKS

Problem
=======
Audit Log plugin installation deadlocks randomly, when X Plugin is enabled.

Analysis
========
X plugin is initialized in the deferred way at server startup. Audit Log plugin
installed by executing the INSTALL PLUGIN query. Lock order of the LOCK_plugin
and LOCK_global_system_variables mutexes used by both initialization can deadlock.

Fix
===
Lock order of the mutexes used by the X Plugin initialization changed.

Reviewed-by
===========
Marc Alff <marc.alff@oracle.com>
Murthy Sidagam <vsidagam@oracle.com>
---
 sql/sql_plugin.cc | 37 ++++++++++++++++++++++++++++---------
 1 file changed, 28 insertions(+), 9 deletions(-)
```

### File: `sql/sql_plugin.cc`

**Changed lines:**
```diff
+/*
+  Initialize variables within THD.
+
+  @param THD Session THD pointer.
+*/
+static void plugin_thd_init_variables(THD *thd) {
+  mysql_mutex_assert_owner(&LOCK_global_system_variables);
+
+  thd->variables = global_system_variables;
+  thd->variables.table_plugin = NULL;
+  thd->variables.temp_table_plugin = NULL;
+
+  thd->variables.dynamic_variables_version = 0;
+  thd->variables.dynamic_variables_size = 0;
+  thd->variables.dynamic_variables_ptr = 0;
+}
+
-  mysql_mutex_lock(&LOCK_global_system_variables);
-  thd->variables = global_system_variables;
-  thd->variables.table_plugin = NULL;
-  thd->variables.temp_table_plugin = NULL;
+  if (!enable_plugins) {
+    mysql_mutex_lock(&LOCK_global_system_variables);
-  thd->variables.dynamic_variables_version = 0;
-  thd->variables.dynamic_variables_size = 0;
-  thd->variables.dynamic_variables_ptr = 0;
+    plugin_thd_init_variables(thd);
-  if (enable_plugins) {
+    mysql_mutex_unlock(&LOCK_global_system_variables);
+  } else {
+    mysql_mutex_lock(&LOCK_global_system_variables);
+
+    plugin_thd_init_variables(thd);
+
+
+    mysql_mutex_unlock(&LOCK_global_system_variables);
-  mysql_mutex_unlock(&LOCK_global_system_variables);
```
