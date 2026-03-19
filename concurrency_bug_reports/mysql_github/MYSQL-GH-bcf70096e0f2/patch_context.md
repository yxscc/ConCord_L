# Patch Context: MYSQL-GH-bcf70096e0f2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bcf70096e0f262732ca6721ad510ae26d8f58824

### Commit Message
```
[PATCH] A follow-up for the patch which implemented new
 type-of-operation-aware metadata locks and added a wait-for graph based
 deadlock detector to the MDL subsystem (this patch fixed bug #46272 "MySQL
 5.4.4, new MDL: unnecessary deadlock" and bug #37346 "innodb does not detect
 deadlock between update and alter table").

Removed unused and redundant method.
---
 sql/mdl.cc | 30 ------------------------------
 sql/mdl.h  |  2 --
 2 files changed, 32 deletions(-)
```

### File: `sql/mdl.cc`

**Changed lines:**
```diff
-/**
-  Acquire global intention exclusive lock.
-
-  @param[in]  mdl_request  Lock request object for lock to be acquired
-
-  @retval  FALSE   Success. The lock has been acquired.
-  @retval  TRUE    Error.
-*/
-
-bool
-MDL_context::acquire_global_intention_exclusive_lock(MDL_request *mdl_request)
-{
-  DBUG_ASSERT(mdl_request->key.mdl_namespace() == MDL_key::GLOBAL &&
-              mdl_request->type == MDL_INTENTION_EXCLUSIVE);
-
-  /*
-    If this is a non-recursive attempt to acquire global intention
-    exclusive lock we might have to wait until active global shared
-    lock or pending requests will go away. Since we won't hold any
-    resources (except associated with open HANDLERs) while doing it
-    deadlocks are not possible.
-  */
-  DBUG_ASSERT(is_lock_owner(MDL_key::GLOBAL, "", "", MDL_INTENTION_EXCLUSIVE) ||
-              ! has_locks() ||
-              (m_trans_sentinel && m_tickets.front() == m_trans_sentinel));
-
-  return acquire_lock(mdl_request);
-}
-
-
```

### File: `sql/mdl.h`

**Changed lines:**
```diff
-  bool acquire_global_intention_exclusive_lock(MDL_request *mdl_request);
-
```
