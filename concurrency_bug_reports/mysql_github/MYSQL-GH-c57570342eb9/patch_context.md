# Patch Context: MYSQL-GH-c57570342eb9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c57570342eb9680665047b3325540faa54bd4ec6

### Commit Message
```
[PATCH] Bug #18883885 INNODB: LATCHING ORDER VIOLATION WHILE
 INSERTING TO BLOB DATA

Problem:

In the latch order checking code, the following assert failed in SyncDebug::lock():

                        ut_a(latches->empty()
                             || latch->m_level == SYNC_LEVEL_VARYING
                             || latch->m_level == SYNC_NO_ORDER_CHECK
                             || latches->back()->m_level == SYNC_NO_ORDER_CHECK
                             || latches->back()->m_level == SYNC_LEVEL_VARYING
                             || latches->back()->m_level >= latch->m_level);


Solution:

There were three issues that we identified:

1.  For intrinsic tables, there is no need to take index->lock.  We now avoid
    taking index->lock for intrinsic tables.
2.  When a SX lock is recursively taken, sync_check_relock() must be called
    instead of sync_check_lock().
3.  If we take an index lock (SYNC_INDEX_TREE), and then the space
    latch (SYNC_FSP) and we recursively take index lock (SYNC_INDEX_TREE), then
    this is not violating the latch order.


rb#6364 approved by Sunny
---
 storage/innobase/btr/btr0btr.cc     |  1 +
 storage/innobase/btr/btr0cur.cc     |  7 ++++++-
 storage/innobase/sync/sync0debug.cc | 12 ++++++++++--
 storage/innobase/sync/sync0rw.cc    |  4 ++--
 4 files changed, 19 insertions(+), 5 deletions(-)
```

### File: `storage/innobase/btr/btr0btr.cc`

**Changed lines:**
```diff
+	    && !dict_table_is_intrinsic(cursor->index->table)
```

### File: `storage/innobase/btr/btr0cur.cc`

**Changed lines:**
```diff
-	if (big_rec_vec) {
+	if (big_rec_vec != NULL && !dict_table_is_intrinsic(index->table)) {
+		ut_ad(mtr_memo_contains_flagged(mtr,
+						dict_index_get_lock(index),
+						MTR_MEMO_X_LOCK |
+						MTR_MEMO_SX_LOCK));
+
```

### File: `storage/innobase/sync/sync0debug.cc`

**Changed lines:**
```diff
+#include <algorithm>
+			Latches::iterator	it = std::find(
+				latches->begin(), latches->end(), latch);
-			     || latches->back()->m_level >= latch->m_level);
+			     || latches->back()->m_level >= latch->m_level
+			     || it != latches->end());
-			latches->push_back(latch);
+			if (it == latches->end()) {
+				latches->push_back(latch);
+			} else {
+				latches->insert(it, latch);
+			}
```

### File: `storage/innobase/sync/sync0rw.cc`

**Changed lines:**
```diff
-Copyright (c) 1995, 2013, Oracle and/or its affiliates. All Rights Reserved.
+Copyright (c) 1995, 2014, Oracle and/or its affiliates. All Rights Reserved.
-		       && (lock->lock_word < 0 || lock->sx_recursive > 1))) {
+		       && (lock->lock_word < 0 || lock->sx_recursive == 1))) {
```
