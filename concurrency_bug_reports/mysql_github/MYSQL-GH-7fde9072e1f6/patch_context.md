# Patch Context: MYSQL-GH-7fde9072e1f6

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7fde9072e1f62b1b3cf857757a3be41cec5c8e48

### Commit Message
```
[PATCH] Bug#32299045: Crash after JOIN::generate_derived_keys,
 concurrent triggers

Problem here is that we access the THD pointer for use with getting
the mem_root pointer for allocating memory in add_derived_key(),
as well as in calls to actual_key_parts() and actual_key_flags().
This happens because we access TABLE::in_use from internal temporary
tables which are associated with triggers. Those triggers have been
transferred from one session to another, but the corresponding in_use
pointers have not been updated.

The fix is to replace use of TABLE::in_use with current_thd.

Reviewed by: Chandan Kunal <chandan.kunal@oracle.com>
---
 sql/sql_select.cc | 18 +++++++++---------
 sql/table.cc      |  2 +-
 2 files changed, 10 insertions(+), 10 deletions(-)
```

### File: `sql/sql_select.cc`

**Changed lines:**
```diff
-  THD *thd = to_field->table->in_use;
+  THD *thd = current_thd;
-    Functional_index_error_handler functional_index_error_handler(
-        to_field, table->in_use);
+    Functional_index_error_handler functional_index_error_handler(to_field,
+                                                                  current_thd);
-        save_json_to_field(table->in_use, to_field, &wr, false))
+        save_json_to_field(current_thd, to_field, &wr, false))
-  assert(!table->in_use->is_error());
+  assert(!current_thd->is_error());
-  if (save_res != TYPE_OK && table->in_use->is_error())
+  if (save_res != TYPE_OK && current_thd->is_error())
-    res = type_conversion_status_to_store_key(table->in_use, save_res);
+    res = type_conversion_status_to_store_key(current_thd, save_res);
-  return key_info->table->in_use->optimizer_switch_flag(
+  return current_thd->optimizer_switch_flag(
-  return key_info->table->in_use->optimizer_switch_flag(
+  return current_thd->optimizer_switch_flag(
```

### File: `sql/table.cc`

**Changed lines:**
```diff
-    THD *thd = field->table->in_use;
+    THD *thd = current_thd;
```
