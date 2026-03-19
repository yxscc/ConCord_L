# Patch Context: MYSQL-GH-271e2d263564

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/271e2d263564af5fce05a0aeb1ec82252abc02a2

### Commit Message
```
[PATCH] BUG#30889192 LOCK_ORDER TOOL MISC ISSUES

Cumulated fixes for known issues affecting the LOCK_ORDER tool to date.

1)

When the file lock_order_dependencies.txt is empty,
the tool reports a syntax error.

Fixed by allowing an empty graph in the debug_lo_parser.yy bison grammar.

2)

The script mysql-test-run fails with --lock-order=1,
and works with --lock-order.

Fixed by using "lock-order=i" when parsing arguments in mysql-test-run.pl

3)

The tool can crash when iterating on the global list of threads.

One issue was that lo_delete_thread() destroyed a thread,
but forgot to remove it from the global thread list,
leaving a dangling pointer in it.

The fix is to add the missing call to
LO_thread::g_threads.remove(lo) in lo_delete_thread().

Another issue was that code iterating on the global thread list
is not always protected by the serialize mutex.

Fixed lo_get_thread_internal_id() and LO_cleanup()
to properly lock the mutex, for safety.

Approved by: Chris Powers <chris.powers@oracle.com>
---
 mysql-test/mysql-test-run.pl |  2 +-
 sql/debug_lo_parser.yy       |  9 +++++++--
 sql/debug_lock_order.cc      | 17 ++++++++++++++---
 3 files changed, 22 insertions(+), 6 deletions(-)
```

### File: `mysql-test/mysql-test-run.pl`

**Changed lines:**
```diff
-    'lock-order'                => \$opt_lock_order,
+    'lock-order=i'              => \$opt_lock_order,
```

### File: `sql/debug_lo_parser.yy`

**Changed lines:**
```diff
-/* Copyright (c) 2018, 2019, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2018, 2020, Oracle and/or its affiliates. All rights reserved.
-      list_of_declarations
+      list_of_declarations_opt
+    ;
+
+list_of_declarations_opt:
+      /* empty */
+    | list_of_declarations
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-/* Copyright (c) 2014, 2019, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2014, 2020, Oracle and/or its affiliates. All rights reserved.
+  PSI_thread *result = nullptr;
+
+  native_mutex_lock(&serialize);
-        return reinterpret_cast<PSI_thread *>(lo);
+        result = reinterpret_cast<PSI_thread *>(lo);
+        break;
-  return nullptr;
+  native_mutex_unlock(&serialize);
+
+  return result;
+    LO_thread::g_threads.remove(lo);
+  native_mutex_lock(&serialize);
+
+  native_mutex_unlock(&serialize);
+
```
