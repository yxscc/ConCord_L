# Patch Context: MYSQL-GH-785e0c5e57a2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/785e0c5e57a2a95b4edb660b988db956fdb43452

### Commit Message
```
[PATCH] Bug#35599395 Change literal 0 to nullptr where appropriate
 [noclose]

Use nullptr rather than zero for arguments to pthread_mutex_init()

Change-Id: Ifb4d51153ac856d6ab316d328a3f0b5a98253224
---
 storage/ndb/src/common/portlib/NdbMutex.cpp | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `storage/ndb/src/common/portlib/NdbMutex.cpp`

**Changed lines:**
```diff
-      result = pthread_mutex_init(p, 0);
+      result = pthread_mutex_init(p, nullptr);
```
