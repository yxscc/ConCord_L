# Patch Context: MYSQL-GH-7201c8019f7a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7201c8019f7a1b485f52fa0dfb13094632c788da

### Commit Message
```
[PATCH] branches/5.1: Fix bug #49001, "SHOW INNODB STATUS deadlock
 info incorrect when deadlock detection aborts". Print the correct lock owner
 when recursive function lock_deadlock_recursive() exceeds its maximum depth
 LOCK_MAX_DEPTH_IN_DEADLOCK_CHECK.

rb://217, approved by Marko.
---
 lock/lock0lock.c | 92 +++++++++++++++++++++++++++++++-----------------
 1 file changed, 60 insertions(+), 32 deletions(-)
```

### File: `lock/lock0lock.c`

**Changed lines:**
```diff
+#define LOCK_EXCEED_MAX_DEPTH	3
-				deadlock! */
+				deadlock!
+				LOCK_EXCEED_MAX_DEPTH if the lock search
+				exceeds max steps and/or max depth. */
-				we return LOCK_VICTIM_IS_START */
+				we return LOCK_EXCEED_MAX_DEPTH */
-				return LOCK_VICTIM_IS_START */
+				return LOCK_EXCEED_MAX_DEPTH */
-	dict_table_t*	table;
-	dict_index_t*	index;
-	if (ret == LOCK_VICTIM_IS_OTHER) {
+	switch (ret) {
+	case LOCK_VICTIM_IS_OTHER:
-
-	}
-	if (ret == LOCK_VICTIM_IS_START) {
-		if (lock_get_type(lock) & LOCK_TABLE) {
-			table = lock->un_member.tab_lock.table;
-			index = NULL;
+	case LOCK_EXCEED_MAX_DEPTH:
+		/* If the lock search exceeds the max step
+		or the max depth, the current trx will be
+		the victim. Print its information. */
+		rewind(lock_latest_err_file);
+		ut_print_timestamp(lock_latest_err_file);
+
+		fputs("TOO DEEP OR LONG SEARCH IN THE LOCK TABLE"
+		      " WAITS-FOR GRAPH, WE WILL ROLL BACK"
+		      " FOLLOWING TRANSACTION \n",
+		      lock_latest_err_file);
+
+		fputs("\n*** TRANSACTION:\n", lock_latest_err_file);
+		      trx_print(lock_latest_err_file, trx, 3000);
+
+		fputs("*** WAITING FOR THIS LOCK TO BE GRANTED:\n",
+		      lock_latest_err_file);
+
+		if (lock_get_type(lock) == LOCK_REC) {
+			lock_rec_print(lock_latest_err_file, lock);
-			index = lock->index;
-			table = index->table;
+			lock_table_print(lock_latest_err_file, lock);
+		break;
-		lock_deadlock_found = TRUE;
-
+	case LOCK_VICTIM_IS_START:
+		break;
-		return(TRUE);
+	default:
... (truncated)
```
