# Patch Context: MYSQL-GH-51a62394f814

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/51a62394f8142a9cb16a5116ab0b18fd96eddff0

### Commit Message
```
[PATCH] BUG#21922532 SERVER CRASH WITH FTS QUERY IN HIGH CONCURRENCY

The root cause is that we access memory 'in_fts_query' of a MYSQL TABLE
after it's closed.

The solution is removing 'in_fts_query' reset in innobase_fts_close_ranking().
because we have already reset the flag when closing TABLE before cleanup.

Reviewed-by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 11183
---
 storage/innobase/handler/ha_innodb.cc | 10 +++++++---
 1 file changed, 7 insertions(+), 3 deletions(-)
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
+	/* Force table to be freed in close_thread_table(). */
+	DBUG_EXECUTE_IF("free_table_in_fts_query",
+		if (prebuilt->in_fts_query) {
+			table->m_needs_reopen = true;
+		}
+	);
+
-	((NEW_FT_INFO*) fts_hdl)->ft_prebuilt->in_fts_query = false;
-
-
```
