# Patch Context: MYSQL-GH-051277c2ffb6

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/051277c2ffb6812cd6de156f869d97c9a3e811ad

### Commit Message
```
[PATCH] Bug#16736461: ATOMIC OPERATIONS USING LOCKS ARE BROKEN, WON'T
 COMPILE

Compiling with -DMY_ATOMIC_MODE_RWLOCKS=1 or on a platform where
we don't support lock-less atomics (e.g. ARM), was broken.

With rwlocks atomics, my_atomic_rwlock_t was declared to consist of
pthread_mutex_t, while the atomics macros assumed that it contained
mysql_mutex_t.
---
 include/atomic/rwlock.h | 29 ++++++++++++++---------------
 1 file changed, 14 insertions(+), 15 deletions(-)
```

### File: `include/atomic/rwlock.h`

**Changed lines:**
```diff
-/* Copyright (c) 2006 MySQL AB, 2009 Sun Microsystems, Inc.
-   Use is subject to license terms.
+/* Copyright (c) 2006, 2013 Oracle and/or its affiliates. All rights reserved.
-typedef struct {pthread_mutex_t rw;} my_atomic_rwlock_t;
+typedef struct {mysql_mutex_t rw;} my_atomic_rwlock_t;
-#define my_atomic_rwlock_destroy(name)     pthread_mutex_destroy(& (name)->rw)
-#define my_atomic_rwlock_init(name)        pthread_mutex_init(& (name)->rw, 0)
-#define my_atomic_rwlock_rdlock(name)      pthread_mutex_lock(& (name)->rw)
-#define my_atomic_rwlock_wrlock(name)      pthread_mutex_lock(& (name)->rw)
-#define my_atomic_rwlock_rdunlock(name)    pthread_mutex_unlock(& (name)->rw)
-#define my_atomic_rwlock_wrunlock(name)    pthread_mutex_unlock(& (name)->rw)
+#define my_atomic_rwlock_destroy(name)     pthread_mutex_destroy(& (name)->rw.m_mutex)
+#define my_atomic_rwlock_init(name)        pthread_mutex_init(& (name)->rw.m_mutex, 0)
+#define my_atomic_rwlock_rdlock(name)      pthread_mutex_lock(& (name)->rw.m_mutex)
+#define my_atomic_rwlock_wrlock(name)      pthread_mutex_lock(& (name)->rw.m_mutex)
+#define my_atomic_rwlock_rdunlock(name)    pthread_mutex_unlock(& (name)->rw.m_mutex)
+#define my_atomic_rwlock_wrunlock(name)    pthread_mutex_unlock(& (name)->rw.m_mutex)
-#define my_atomic_rwlock_destroy(name)     plain_pthread_mutex_destroy(&(name)->rw)
-#define my_atomic_rwlock_init(name)        plain_pthread_mutex_init(&(name)->rw)
-#define my_atomic_rwlock_rdlock(name)      plain_pthread_mutex_lock(&(name)->rw)
-#define my_atomic_rwlock_wrlock(name)      plain_pthread_mutex_lock(&(name)->rw)
-#define my_atomic_rwlock_rdunlock(name)    plain_pthread_mutex_unlock(&(name)->rw)
-#define my_atomic_rwlock_wrunlock(name)    plain_pthread_mutex_unlock(&(name)->rw)
+#define my_atomic_rwlock_destroy(name)     plain_pthread_mutex_destroy(&(name)->rw.m_mutex)
+#define my_atomic_rwlock_init(name)        plain_pthread_mutex_init(&(name)->rw.m_mutex)
+#define my_atomic_rwlock_rdlock(name)      plain_pthread_mutex_lock(&(name)->rw.m_mutex)
+#define my_atomic_rwlock_wrlock(name)      plain_pthread_mutex_lock(&(name)->rw.m_mutex)
+#define my_atomic_rwlock_rdunlock(name)    plain_pthread_mutex_unlock(&(name)->rw.m_mutex)
+#define my_atomic_rwlock_wrunlock(name)    plain_pthread_mutex_unlock(&(name)->rw.m_mutex)
```
