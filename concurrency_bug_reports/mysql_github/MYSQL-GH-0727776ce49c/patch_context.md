# Patch Context: MYSQL-GH-0727776ce49c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0727776ce49c2ee8d1c776c08b639b61e3a1280a

### Commit Message
```
[PATCH] Bug #103354 RENAME MUTEX_ENTER/EXIT CALLS RELATED TO
 DICT_SYS_MUTEX WITH SOMETHING VERBOSE

Issue
=====
The contention for dict_sys_mutex is climbing up in trunk and we need to reduce
the contention. The first step towards this is to rename all the
mutex_enter(&dict_sys_mutex) and mutex_exit(&dict_sys_mutex) calls with
dict_sys_mutex_enter() and dict_sys_mutex_exit() calls so that it's easier
to find out the actual callers.

Fix
===
Rename mutex_enter/exit calls to dict_sys_mutex_enter/exit.

Reviewed-by: Rahul Agarkar <rahul.agarkar@oracle.com>
RB: 26238
---
 storage/innobase/api/api0api.cc           |   4 +-
 storage/innobase/btr/btr0sea.cc           |  14 +--
 storage/innobase/dict/dict0boot.cc        |  22 ++--
 storage/innobase/dict/dict0crea.cc        |  14 +--
 storage/innobase/dict/dict0dd.cc          | 100 ++++++++---------
 storage/innobase/dict/dict0dict.cc        | 128 +++++++++++-----------
 storage/innobase/dict/dict0load.cc        |  42 +++----
 storage/innobase/dict/dict0stats.cc       |  20 ++--
 storage/innobase/dict/dict0stats_bg.cc    |  14 +--
 storage/innobase/dict/dict0upgrade.cc     |  28 ++---
 storage/innobase/fts/fts0fts.cc           |  54 ++++-----
 storage/innobase/fts/fts0opt.cc           |   6 +-
 storage/innobase/fts/fts0sql.cc           |   4 +-
 storage/innobase/handler/ha_innodb.cc     |  98 ++++++++---------
 storage/innobase/handler/ha_innopart.cc   |  16 +--
 storage/innobase/handler/handler0alter.cc |  94 ++++++++--------
 storage/innobase/handler/i_s.cc           |  90 +++++++--------
 storage/innobase/include/dict0boot.ic     |   4 +-
 storage/innobase/include/dict0dd.ic       |  10 +-
 storage/innobase/include/dict0dict.h      |   8 ++
 storage/innobase/include/dict0dict.ic     |  16 +--
 storage/innobase/include/dict0priv.ic     |   4 +-
 storage/innobase/include/dict0stats.ic    |   2 +-
 storage/innobase/include/dict0stats_bg.ic |   2 +-
 storage/innobase/lock/lock0wait.cc        |   2 +-
 storage/innobase/log/lo
```

### File: `storage/innobase/api/api0api.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
```

### File: `storage/innobase/btr/btr0sea.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  if (index->table->n_ref_count == 0 && !mutex_own(&dict_sys->mutex)).
+  if (index->table->n_ref_count == 0 && !dict_sys_mutex_own()).
-      ut_ad(index->table->n_ref_count > 0 || mutex_own(&dict_sys->mutex));
+      ut_ad(index->table->n_ref_count > 0 || dict_sys_mutex_own());
```

### File: `storage/innobase/dict/dict0boot.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/dict/dict0crea.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex) || index->table->is_intrinsic());
+  ut_ad(dict_sys_mutex_own() || index->table->is_intrinsic());
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
```

### File: `storage/innobase/dict/dict0dd.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-          mutex_exit(&dict_sys->mutex);
+          dict_sys_mutex_exit();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-  ut_ad(dict_locked == mutex_own(&dict_sys->mutex));
+  ut_ad(dict_locked == dict_sys_mutex_own());
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
... (truncated)
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
-void dict_mutex_enter_for_mysql(void) { mutex_enter(&dict_sys->mutex); }
+void dict_mutex_enter_for_mysql(void) { dict_sys_mutex_enter(); }
-void dict_mutex_exit_for_mysql(void) { mutex_exit(&dict_sys->mutex); }
+void dict_mutex_exit_for_mysql(void) { dict_sys_mutex_exit(); }
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
... (truncated)
```

### File: `storage/innobase/dict/dict0load.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
```

### File: `storage/innobase/dict/dict0stats.cc`

**Changed lines:**
```diff
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
```

### File: `storage/innobase/dict/dict0stats_bg.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
```

### File: `storage/innobase/dict/dict0upgrade.cc`

**Changed lines:**
```diff
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
```

### File: `storage/innobase/fts/fts0fts.cc`

**Changed lines:**
```diff
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_d(mutex_enter(&dict_sys->mutex));
+  ut_d(dict_sys_mutex_enter());
-  ut_d(mutex_exit(&dict_sys->mutex));
+  ut_d(dict_sys_mutex_exit());
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
... (truncated)
```

### File: `storage/innobase/fts/fts0opt.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
```

### File: `storage/innobase/fts/fts0sql.cc`

**Changed lines:**
```diff
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-          mutex_exit(&dict_sys->mutex);
+          dict_sys_mutex_exit();
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-          mutex_exit(&dict_sys->mutex);
+          dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-  ut_ad(!mutex_own(&dict_sys->mutex));
-  mutex_enter(&dict_sys->mutex);
+  ut_ad(!dict_sys_mutex_own());
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
... (truncated)
```

### File: `storage/innobase/handler/ha_innopart.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
```

### File: `storage/innobase/handler/handler0alter.cc`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-          mutex_exit(&dict_sys->mutex);
+          dict_sys_mutex_exit();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-        ut_ad(mutex_own(&dict_sys->mutex));
+        ut_ad(dict_sys_mutex_own());
-    ut_ad(mutex_own(&dict_sys->mutex));
+    ut_ad(dict_sys_mutex_own());
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      ut_d(mutex_enter(&dict_sys->mutex));
+      ut_d(dict_sys_mutex_enter());
-      ut_d(mutex_exit(&dict_sys->mutex));
+      ut_d(dict_sys_mutex_exit());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_d(mutex_enter(&dict_sys->mutex));
+  ut_d(dict_sys_mutex_enter());
-  ut_d(mutex_exit(&dict_sys->mutex));
+  ut_d(dict_sys_mutex_exit());
-    ut_d(mutex_enter(&dict_sys->mutex));
+    ut_d(dict_sys_mutex_enter());
-    ut_d(mutex_exit(&dict_sys->mutex));
+    ut_d(dict_sys_mutex_exit());
... (truncated)
```

### File: `storage/innobase/handler/i_s.cc`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_exit();
+      dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
... (truncated)
```

### File: `storage/innobase/include/dict0boot.ic`

**Changed lines:**
```diff
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
```

### File: `storage/innobase/include/dict0dd.ic`

**Changed lines:**
```diff
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/include/dict0dict.h`

**Changed lines:**
```diff
+#define dict_sys_mutex_enter() mutex_enter(&dict_sys->mutex)
+
+#define dict_sys_mutex_exit() mutex_exit(&dict_sys->mutex)
+
+#define dict_sys_mutex_own() mutex_own(&dict_sys->mutex)
+
+#define dict_sys_mutex_free() mutex_free(&dict_sys->mutex)
+
```

### File: `storage/innobase/include/dict0dict.ic`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex) || is_intrinsic());
+  ut_ad(dict_sys_mutex_own() || is_intrinsic());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
```

### File: `storage/innobase/include/dict0priv.ic`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
```

### File: `storage/innobase/include/dict0stats.ic`

**Changed lines:**
```diff
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
```

### File: `storage/innobase/include/dict0stats_bg.ic`

**Changed lines:**
```diff
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
```

### File: `storage/innobase/lock/lock0wait.cc`

**Changed lines:**
```diff
-      ut_ad(!mutex_own(&dict_sys->mutex));
+      ut_ad(!dict_sys_mutex_own());
```

### File: `storage/innobase/log/log0ddl.cc`

**Changed lines:**
```diff
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
-  mutex_exit(&dict_sys->mutex);
+  ut_ad(dict_sys_mutex_own());
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  ut_ad(mutex_own(&dict_sys->mutex));
-  mutex_exit(&dict_sys->mutex);
+  ut_ad(dict_sys_mutex_own());
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/log/log0recv.cc`

**Changed lines:**
```diff
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/pars/pars0pars.cc`

**Changed lines:**
```diff
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
```

### File: `storage/innobase/que/que0que.cc`

**Changed lines:**
```diff
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
```

### File: `storage/innobase/row/row0import.cc`

**Changed lines:**
```diff
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/row/row0ins.cc`

**Changed lines:**
```diff
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/row/row0mysql.cc`

**Changed lines:**
```diff
-    ut_ad(!mutex_own(&dict_sys->mutex));
+    ut_ad(!dict_sys_mutex_own());
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  ut_ad(!mutex_own(&dict_sys->mutex));
+  ut_ad(!dict_sys_mutex_own());
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-  ut_ad(mutex_own(&dict_sys->mutex));
+  ut_ad(dict_sys_mutex_own());
-  mutex_exit(&dict_sys->mutex);
+  dict_sys_mutex_exit();
-  mutex_enter(&dict_sys->mutex);
+  dict_sys_mutex_enter();
-    ut_ad(mutex_own(&dict_sys->mutex));
+    ut_ad(dict_sys_mutex_own());
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-        ut_ad(mutex_own(&dict_sys->mutex));
-        mutex_exit(&dict_sys->mutex);
+        ut_ad(dict_sys_mutex_own());
+        dict_sys_mutex_exit();
-        mutex_enter(&dict_sys->mutex);
+        dict_sys_mutex_enter();
```

### File: `storage/innobase/row/row0purge.cc`

**Changed lines:**
```diff
-      mutex_enter(&dict_sys->mutex);
+      dict_sys_mutex_enter();
-        mutex_exit(&dict_sys->mutex);
+        dict_sys_mutex_exit();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_enter(&dict_sys->mutex);
+    dict_sys_mutex_enter();
-      mutex_exit(&dict_sys->mutex);
+      dict_sys_mutex_exit();
-    mutex_exit(&dict_sys->mutex);
+    dict_sys_mutex_exit();
```

### File: `storage/innobase/trx/trx0trx.cc`

**Changed lines:**
```diff
-          mutex_enter(&dict_sys->mutex);
+          dict_sys_mutex_enter();
-          mutex_exit(&dict_sys->mutex);
+          dict_sys_mutex_exit();
```
