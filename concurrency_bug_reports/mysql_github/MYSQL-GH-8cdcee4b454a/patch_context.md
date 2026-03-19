# Patch Context: MYSQL-GH-8cdcee4b454a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8cdcee4b454ab7e7f5063d030c16360ed7e497da

### Commit Message
```
[PATCH] Bug #26334475 ROLLBACK OF UPDATE STMT TRIES TO ACCESS FREED
 INDEX ONLINE LOG

Problem:
========
   Rollback of concurrent update statement during online ddl leads to access
the freed index online log.

Solution:
========
   Before accessing online log, check whether the index is being created online.

Reviewed-by: Satya Bodapati <satya.bodapati@oracle.com>
RB: 17534
---
 storage/innobase/row/row0log.cc  | 24 ++++++++++++------------
 storage/innobase/row/row0umod.cc |  3 +++
 2 files changed, 15 insertions(+), 12 deletions(-)
```

### File: `storage/innobase/row/row0log.cc`

**Changed lines:**
```diff
+	if (index->is_corrupted()
+	    || !dict_index_is_online_ddl(index)
+	    || index->online_log->error != DB_SUCCESS) {
+		return;
+	}
+
-	if (index->is_corrupted()
-	    || !dict_index_is_online_ddl(index)
-	    || index->online_log->error != DB_SUCCESS) {
-		return;
-	}
-
+	if (index->is_corrupted()
+	    || !dict_index_is_online_ddl(index)
+	    || index->online_log->error != DB_SUCCESS) {
+		return;
+	}
+
-	if (index->is_corrupted()
-	    || !dict_index_is_online_ddl(index)
-	    || index->online_log->error != DB_SUCCESS) {
-		return;
-	}
-
```

### File: `storage/innobase/row/row0umod.cc`

**Changed lines:**
```diff
+#include <debug_sync.h>
+	DEBUG_SYNC(current_thd, "row_undo_mod_clust");
+
```
