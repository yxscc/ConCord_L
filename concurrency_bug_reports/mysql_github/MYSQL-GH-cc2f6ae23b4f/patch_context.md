# Patch Context: MYSQL-GH-cc2f6ae23b4f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/cc2f6ae23b4fc531a310a7bcd61fb78c3598d051

### Commit Message
```
[PATCH] Bug#38591905: Build errors when using -DWITH_LOCK_ORDER=ON

Compiling trunk is broken when building the source configured
with -DWITH_LOCK_ORDER=ON.
With the given configuration, declarations for several performance
schema methods become unavailable, due to being protected with

To resolve the issue, methods must be invoked via PSI_THREAD_CALL() macro.

Change-Id: Ia5c8cdc80f684e237eb6e7d34769b9e67eae8176
---
 storage/perfschema/service_pfs_resource_group.cc | 13 +++++++------
 1 file changed, 7 insertions(+), 6 deletions(-)
```

### File: `storage/perfschema/service_pfs_resource_group.cc`

**Changed lines:**
```diff
-  return pfs_set_thread_resource_group_vc(group_name, group_name_len,
-                                          user_data);
+  return PSI_THREAD_CALL(set_thread_resource_group)(group_name, group_name_len,
+                                                    user_data);
-  return pfs_set_thread_resource_group_by_id_vc(thread, thread_id, group_name,
-                                                group_name_len, user_data);
+  return PSI_THREAD_CALL(set_thread_resource_group_by_id)(
+      thread, thread_id, group_name, group_name_len, user_data);
-  return pfs_get_thread_system_attrs_vc(thread_attrs);
+  return PSI_THREAD_CALL(get_thread_system_attrs)(thread_attrs);
-  return pfs_get_thread_system_attrs_by_id_vc(thread, thread_id, thread_attrs);
+  return PSI_THREAD_CALL(get_thread_system_attrs_by_id)(thread, thread_id,
+                                                        thread_attrs);
```
