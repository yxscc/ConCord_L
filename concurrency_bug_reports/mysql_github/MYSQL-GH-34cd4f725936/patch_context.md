# Patch Context: MYSQL-GH-34cd4f725936

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/34cd4f725936c7943c2e5adca236cc03b54c58ea

### Commit Message
```
[PATCH] Bug#28510691 TSAN: DATA RACE IN SAFE_MUTEX IMPLEMENTATION

Fix data races in safe_mutex_assert_owner() and
safe_mutex_assert_not_owner() by locking safe_mutex_t::global
mutex before inspecting safe_mutex_t contents.

No consequences for release builds as SAFE_MUTEX is
only used for debug builds.

Change-Id: I98745a4301ce724e3f51ba9343e66b7e72165fab
---
 include/thr_mutex.h | 10 +++++++---
 1 file changed, 7 insertions(+), 3 deletions(-)
```

### File: `include/thr_mutex.h`

**Changed lines:**
```diff
-/* Copyright (c) 2014, 2017, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2014, 2018, Oracle and/or its affiliates. All rights reserved.
-static inline void safe_mutex_assert_owner(const safe_mutex_t *mp) {
+static inline void safe_mutex_assert_owner(safe_mutex_t *mp) {
+  native_mutex_lock(&mp->global);
+  native_mutex_unlock(&mp->global);
-static inline void safe_mutex_assert_not_owner(const safe_mutex_t *mp) {
+static inline void safe_mutex_assert_not_owner(safe_mutex_t *mp) {
+  native_mutex_lock(&mp->global);
+  native_mutex_unlock(&mp->global);
```
