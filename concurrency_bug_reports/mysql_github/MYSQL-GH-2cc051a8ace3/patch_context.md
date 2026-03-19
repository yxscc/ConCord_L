# Patch Context: MYSQL-GH-2cc051a8ace3

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2cc051a8ace3c28da8a2068cdd2af6df7685c84b

### Commit Message
```
[PATCH] Bug#26762517 - DEADLOCKCHECKER::SEARCH IN LOCK/LOCK0LOCK.CC

Problem:
--------
The DD tables mysql/table_stats, mysql/index_stats are now
updated via attachable RW transactions. It is possible that
they update the same row from different attachable RW
transactions leading to deadlock.

Fix:
----
Although a proper MDL would have prevented deadlock on this table,
since these are stats tables, server wants to handle deadlock
error and abort the update from attachable RW-trx by I_S SELECT.

On debug builds, InnoDB asserts that deadlock on DD tables shouldn't be possible.
In this fix, for these tables, we give exemption to deadlock assert
and return deadlock error to server.

Also exempt these tables from GAP lock assert.

Reviewed-By: Bin Su <bin.x.su@oracle.com>
RB: 17347
---
 storage/innobase/lock/lock0lock.cc | 26 ++++++++++++++++++--------
 1 file changed, 18 insertions(+), 8 deletions(-)
```

### File: `storage/innobase/lock/lock0lock.cc`

**Changed lines:**
```diff
-		      "mysql/st_spatial_reference_systems") != 0
+		      "mysql/st_spatial_reference_systems") == nullptr
-		      "mysql/innodb_table_stats") != 0
+		      "mysql/innodb_table_stats") == nullptr
-		      "mysql/innodb_index_stats") != 0) {
+		      "mysql/innodb_index_stats") == nullptr
+	    && strstr(m_index->table->name.m_name,
+		      "mysql/table_stats") == nullptr
+	    && strstr(m_index->table->name.m_name,
+		      "mysql/index_stats") == nullptr) {
-		ut_ad(((m_mode - (LOCK_MODE_MASK & m_mode))
-		       - (LOCK_TYPE_MASK & m_mode)
-		       - (LOCK_WAIT & m_mode)) == LOCK_REC_NOT_GAP);
+		ut_ad(lock_rec_get_rec_not_gap(lock));
-			     && lock->index->table->skip_gap_locks())
+			     && lock->index->table->skip_gap_locks()
+			     && strstr(lock->index->table->name.m_name,
+				       "mysql/table_stats") == nullptr
+			     && strstr(lock->index->table->name.m_name,
+				       "mysql/index_stats") == nullptr)
-				&& wait_index->table->skip_gap_locks())) {
+				&& wait_index->table->skip_gap_locks()
+				&& strstr(wait_index->table->name.m_name,
+					  "mysql/table_stats") == nullptr
+				&& strstr(wait_index->table->name.m_name,
+					  "mysql/index_stats") == nullptr)) {
```
