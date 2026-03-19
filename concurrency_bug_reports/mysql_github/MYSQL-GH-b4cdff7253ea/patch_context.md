# Patch Context: MYSQL-GH-b4cdff7253ea

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b4cdff7253eaa634ad35ae0e08410e5aa716bd49

### Commit Message
```
[PATCH] BUG#25833228 - DEADLOCK WITH DICT_PERSIST->LOCK

The deadlock is between dict_persist->lock and index->lock.
The incorrect order is that dict_persist->lock is held before index->lock
acquisition. So the solution is to make sure dict_persist->lock is
acquired right after index->lock during insertion.

Reviewed by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 16088
---
 storage/innobase/row/row0ins.cc | 36 ++++++++++++++++-----------------
 1 file changed, 17 insertions(+), 19 deletions(-)
```

### File: `storage/innobase/row/row0ins.cc`

**Changed lines:**
```diff
-	} else {
-
-		/* We do logging first to prevent further potential deadlock.
-		Also, no need to write logs for all intermediate tables,
-		since we can set it at last only once */
-		if (!index->table->skip_alter_undo
-		    && dict_table_has_autoinc_col(index->table)) {
-
-			ib_uint64_t counter = row_get_autoinc_counter(
-				entry, index->table->autoinc_field_no);
-
-			if (counter != 0) {
-				/* We always log the counter before real
-				insertion. So even if there was a failure later,
-				current counter still gets persisted and never
-				re-used, as long as the log gets flushed */
-				autoinc_mtr.log(index->table, counter);
-			}
-		}
+	/* Write logs for AUTOINC right after index lock has been got and
+	before any further resource acquisitions to prevent deadlock.
+	No need to log for temporary tables and intermediate tables */
+	if (!index->table->is_temporary() && !index->table->skip_alter_undo
+	    && dict_table_has_autoinc_col(index->table)) {
+		ib_uint64_t counter = row_get_autoinc_counter(
+			entry, index->table->autoinc_field_no);
+
+		if (counter != 0) {
+			/* We always log the counter before real
+			insertion. So even if there was a failure later,
+			current counter still gets persisted and never
+			re-used, as long as the log gets flushed */
+			autoinc_mtr.log(index->table, counter);
+		}
+	}
+
```
