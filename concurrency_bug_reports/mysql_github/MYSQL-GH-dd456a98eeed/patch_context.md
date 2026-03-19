# Patch Context: MYSQL-GH-dd456a98eeed

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/dd456a98eeed8f32b8cce4ae4572c9f0cc30436f

### Commit Message
```
[PATCH] Bug#21522888: DATA RACE ON SAFE MUTEX MP->FILE

Fix potential race condition in safe mutex implementation by
making sure mp->global_mutex is locked when accessing mp->file.

Note that this affects debug builds only (or to be more exact,
it only affects safe mutex implementation which is only turned
on by default for debug builds).
---
 mysys/thr_mutex.c | 7 ++++++-
 1 file changed, 6 insertions(+), 1 deletion(-)
```

### File: `mysys/thr_mutex.c`

**Changed lines:**
```diff
+  native_mutex_lock(&mp->global);
+    native_mutex_unlock(&mp->global);
-  native_mutex_lock(&mp->global);
+  native_mutex_lock(&mp->global);
+    native_mutex_unlock(&mp->global);
+    native_mutex_unlock(&mp->global);
+  native_mutex_unlock(&mp->global);
```
