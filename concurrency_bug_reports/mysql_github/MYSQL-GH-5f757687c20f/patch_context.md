# Patch Context: MYSQL-GH-5f757687c20f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/5f757687c20f2ffc4f93fc3d3918737dfef9bbc7

### Commit Message
```
[PATCH] Revert "Bug#28938810 LOCK_ORDER: X PLUGIN STARTUP AND AUDIT
 PLUGIN INSTALLATION DEADLOCKS"

---
 sql/sql_plugin.cc | 37 +++++++++----------------------------
 1 file changed, 9 insertions(+), 28 deletions(-)
```

### File: `sql/sql_plugin.cc`

**Changed lines:**
```diff
-/*
-  Initialize variables within THD.
-
-  @param THD Session THD pointer.
-*/
-static void plugin_thd_init_variables(THD *thd) {
-  mysql_mutex_assert_owner(&LOCK_global_system_variables);
-
-  thd->variables = global_system_variables;
-  thd->variables.table_plugin = NULL;
-  thd->variables.temp_table_plugin = NULL;
-
-  thd->variables.dynamic_variables_version = 0;
-  thd->variables.dynamic_variables_size = 0;
-  thd->variables.dynamic_variables_ptr = 0;
-}
-
-  if (!enable_plugins) {
-    mysql_mutex_lock(&LOCK_global_system_variables);
+  mysql_mutex_lock(&LOCK_global_system_variables);
+  thd->variables = global_system_variables;
+  thd->variables.table_plugin = NULL;
+  thd->variables.temp_table_plugin = NULL;
-    plugin_thd_init_variables(thd);
+  thd->variables.dynamic_variables_version = 0;
+  thd->variables.dynamic_variables_size = 0;
+  thd->variables.dynamic_variables_ptr = 0;
-    mysql_mutex_unlock(&LOCK_global_system_variables);
-  } else {
+  if (enable_plugins) {
-    mysql_mutex_lock(&LOCK_global_system_variables);
-
-    plugin_thd_init_variables(thd);
-
-
-    mysql_mutex_unlock(&LOCK_global_system_variables);
+  mysql_mutex_unlock(&LOCK_global_system_variables);
```
