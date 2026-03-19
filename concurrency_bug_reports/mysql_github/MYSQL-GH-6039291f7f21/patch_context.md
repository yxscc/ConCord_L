# Patch Context: MYSQL-GH-6039291f7f21

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6039291f7f2158075a74afa8d8012dd0b9ebbec5

### Commit Message
```
[PATCH] Bug #32901419: PROBABLE RACE IN
 PERSISTED_VARIABLES_CACHE::GET_VARIABLE_VALUE RB#26614

Do copying of volatile data while holding the lock.
---
 sql/persisted_variable.cc                         | 3 +--
 sql/server_component/clone_protocol_service.cc    | 4 ++--
 sql/server_component/component_sys_var_service.cc | 2 +-
 3 files changed, 4 insertions(+), 5 deletions(-)
```

### File: `sql/persisted_variable.cc`

**Changed lines:**
```diff
-  mysql_mutex_unlock(&LOCK_global_system_variables);
-
+  mysql_mutex_unlock(&LOCK_global_system_variables);
```

### File: `sql/server_component/clone_protocol_service.cc`

**Changed lines:**
```diff
-  mysql_mutex_unlock(&LOCK_global_system_variables);
-
+
+  mysql_mutex_unlock(&LOCK_global_system_variables);
```

### File: `sql/server_component/component_sys_var_service.cc`

**Changed lines:**
```diff
-  mysql_mutex_unlock(&LOCK_global_system_variables);
+  mysql_mutex_unlock(&LOCK_global_system_variables);
```
