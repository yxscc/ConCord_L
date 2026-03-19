# Patch Context: MYSQL-GH-c7d0df6b872b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c7d0df6b872b60b7f0a67f69ecdc85c188792f7a

### Commit Message
```
[PATCH] Bug#32912868: dict_table_x_lock_indexes() can cause deadlock
 with concurrent purge operations

Confirmed carefully also other possibility with index latch order and implicit latch order.
This bug has the both 2 aspects.

[A] Indexes latch order in same table is [secondary --> primary]
 We should be along with description in sync0type.h.
 The current dict_table_x_lock_indexes() violates the order.
 Better to be fixed.

[B] Even if dict_table_x_lock_indexes() is atomic operation,
 still might cause deadlock with
 "[secondary index page]-->[primary index latch]-->[primary index page]"
 operation. (if dict_table_x_lock_indexes() caller will access to [secondary index page].)
 That seems to be allowed order, and included to purge and rollback paths.
 So, dict_table_x_lock_indexes() should exclude other threads' concurrent accesses.
 - User threads: already excluded by mysqld MDL
 - Purge: ## needs to stop during getting latch ##
 - Rollback after recovery: ## needed to be ended already ##

Fixing [B] is enough to fix this bug.
But also [A] is better to be fixed for future fail-tolerance.

(for 5.7 only)
"TRUNCATE TABLE" path also calls dict_table_x_lock_indexes(), and fixed.

Change-Id: I0673af125aef2f4cc14d8b86a3816c71c5becc8a
---
 .../suite/innodb/r/innodb-truncate-debug.result |  2 +-
 .../suite/innodb/t/innodb-truncate-debug.test   |  3 +++
 storage/innobase/dict/dict0dict.cc              | 17 +++++++++++++++++
 storage/innobase/include/dict0dict.h            |  6 ++++++
 storage/innobase/include/dict0dict.ic           |  6 +++++-
 storage/innobase/include/trx0roll.h             |  6 ++++++
 storage/innobase/include/trx0roll.ic            |  9 +++++++++
 storage/innobase/log/log0log.cc                 |  4 ++--
 storage/innobase/row/row0quiesce.cc             | 14 ++++++++++++++
 storage/innobase/row/row0trunc.cc               | 15 +++++++++++++++
 10 files changed, 78 insertions(+), 4 deletions(-)
```

### File: `mysql-test/suite/innodb/r/innodb-truncate-debug.result`

**Changed lines:**
```diff
-Pattern "InnoDB: Record with space id \d+ belongs to table which is being truncated or tablespace which is missing therefore skipping this undo record." found
+Pattern "InnoDB: Record with space id \d+ belongs to table which is being truncated or tablespace which is missing therefore skipping this undo record." not found
```

### File: `mysql-test/suite/innodb/t/innodb-truncate-debug.test`

**Changed lines:**
```diff
+# Note: Because of fix for bug#32912868,
+#       truncate table doesn't allow concurrent purge operations.
+#       So, this test might not work as intended, or not needed.
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
+#ifdef UNIV_DEBUG
+#include "trx0purge.h"
+#endif /* !UNIV_DEBUG */
+
+#ifndef UNIV_HOTBACKUP
+#ifdef UNIV_DEBUG
+/** Validate no active background threads to cause purge or rollback
+operations. */
+void
+dict_validate_no_purge_rollback_threads() {
+	/* No concurrent background threads to access to the table */
+	ut_ad(trx_purge_state() == PURGE_STATE_STOP
+	      || trx_purge_state() == PURGE_STATE_DISABLED);
+	ut_ad(!trx_rollback_or_clean_is_active);
+}
+#endif /* UNIV_DEBUG */
+#endif /* !UNIV_HOTBACKUP */
```

### File: `storage/innobase/include/dict0dict.h`

**Changed lines:**
```diff
+#ifdef UNIV_DEBUG
+/** Validate no active background threads to cause purge or rollback
+operations. */
+void
+dict_validate_no_purge_rollback_threads();
+#endif /* UNIV_DEBUG */
```

### File: `storage/innobase/include/dict0dict.ic`

**Changed lines:**
```diff
+	dict_index_t*   clustered_index;
+	ut_d(dict_validate_no_purge_rollback_threads());
-	for (index = dict_table_get_first_index(table);
+	clustered_index = dict_table_get_first_index(table);
+	for (index = dict_table_get_next_index(clustered_index);
+	rw_lock_x_lock(dict_index_get_lock(clustered_index));
```

### File: `storage/innobase/include/trx0roll.h`

**Changed lines:**
```diff
+/*******************************************************************//**
+Waits for rollback after recovery end. */
+UNIV_INLINE
+void
+trx_rollback_or_clean_wait();
+
```

### File: `storage/innobase/include/trx0roll.ic`

**Changed lines:**
```diff
+/*******************************************************************//**
+Waits for rollback after recovery end. */
+UNIV_INLINE
+void
+trx_rollback_or_clean_wait() {
+	while (trx_rollback_or_clean_is_active) {
+		os_thread_sleep(100000);
+	}
+}
```

### File: `storage/innobase/log/log0log.cc`

**Changed lines:**
```diff
-	while (srv_fast_shutdown == 0 && trx_rollback_or_clean_is_active) {
+	if (srv_fast_shutdown == 0) {
-		os_thread_sleep(100000);
+		trx_rollback_or_clean_wait();
```

### File: `storage/innobase/row/row0quiesce.cc`

**Changed lines:**
```diff
+#include "trx0roll.h"
+	/* We should wait until rollback after recovery end,
+	to lock the table consistently. */
+	trx_rollback_or_clean_wait();
+
+	if (trx_purge_state() != PURGE_STATE_DISABLED) {
+		/* We should stop purge to lock the table consistently. */
+		trx_purge_stop();
+	}
+
+	if (trx_purge_state() != PURGE_STATE_DISABLED) {
+		trx_purge_run();
+	}
+
```

### File: `storage/innobase/row/row0trunc.cc`

**Changed lines:**
```diff
+#include "trx0purge.h"
+#include "trx0roll.h"
+	if (trx_purge_state() != PURGE_STATE_DISABLED) {
+		trx_purge_run();
+	}
+
+	/* We should wait until rollback after recovery end,
+	to lock the table consistently. */
+	trx_rollback_or_clean_wait();
+
+	if (trx_purge_state() != PURGE_STATE_DISABLED) {
+		/* We should stop purge to lock the table consistently. */
+		trx_purge_stop();
+	}
+
```
