# Patch Context: MYSQL-GH-aca82cfa8432

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/aca82cfa843222311d68e91482adf6fd7bc54f37

### Commit Message
```
[PATCH] A couple of fixes to address issues found by Michael: 1)
 Initialized local variable "new_primary" in add_index() as error condition
 could jump before its value was assigned. 2) Enhance synchronization at the
 last step FTS cache sync at server shutdown time

---
 .../innodb_fts/r/innodb-fts-stopword.result   |  6 +-
 .../innodb_fts/t/innodb-fts-stopword.test     |  6 +-
 mysql-test/suite/sys_vars/r/all_vars.result   |  8 +--
 storage/innobase/fut/fts0opt.c                | 17 +++++-
 storage/innobase/fut/fut0fut.c                | 59 ++++++++++++-------
 storage/innobase/handler/ha_innodb.cc         | 22 +++----
 storage/innobase/handler/handler0alter.cc     | 12 ++--
 storage/innobase/include/sync0sync.h          |  4 +-
 8 files changed, 81 insertions(+), 53 deletions(-)
```

### File: `mysql-test/suite/innodb_fts/r/innodb-fts-stopword.result`

**Changed lines:**
```diff
-select @@innodb_use_stopword;
-@@innodb_use_stopword
+select @@innodb_ft_enable_stopword;
+@@innodb_ft_enable_stopword
-SET GLOBAL innodb_use_stopword=1;
+SET GLOBAL innodb_ft_enable_stopword=1;
```

### File: `mysql-test/suite/innodb_fts/t/innodb-fts-stopword.test`

**Changed lines:**
```diff
-let $innodb_use_stopword_orig=`select @@innodb_use_stopword`;
+let $innodb_ft_enable_stopword_orig=`select @@innodb_ft_enable_stopword`;
-select @@innodb_use_stopword;
+select @@innodb_ft_enable_stopword;
-eval SET GLOBAL innodb_use_stopword=$innodb_use_stopword_orig;
+eval SET GLOBAL innodb_ft_enable_stopword=$innodb_ft_enable_stopword_orig;
```

### File: `mysql-test/suite/sys_vars/r/all_vars.result`

**Changed lines:**
```diff
-INNODB_FTS_INTERNAL_TBL_NAME
-INNODB_FTS_INTERNAL_TBL_NAME
+INNODB_FT_AUX_TABLE
+INNODB_FT_AUX_TABLE
+INNODB_FT_ENABLE_STOPWORD
+INNODB_FT_ENABLE_STOPWORD
-INNODB_USE_STOPWORD
-INNODB_USE_STOPWORD
```

### File: `storage/innobase/fut/fts0opt.c`

**Changed lines:**
```diff
+	/* Lock dict_operation_lock to make sure no DDL happening */
+	rw_lock_x_lock(&dict_operation_lock);
-		for (i = 0; i < ib_vector_size(tables);
-		     i++) {
+		for (i = 0; i < ib_vector_size(tables); i++) {
-				fts_sync_table(slot->table);
+				dict_table_t*	table;
+
+			        table = dict_table_open_on_name_no_stats(
+					slot->table->name, FALSE,
+					DICT_ERR_IGNORE_INDEX_ROOT);
+
+				if (table) {
+					fts_sync_table(table);
+					dict_table_close(table, FALSE);
+				}
+	rw_lock_x_unlock(&dict_operation_lock);
```

### File: `storage/innobase/fut/fut0fut.c`

**Changed lines:**
```diff
+	ibool		has_fts = TRUE;
-	fts_doc_init(&doc);
-	doc.found = TRUE;
-
-	get_doc = ib_vector_get(cache->get_docs, 0);
+	if (ib_vector_is_empty(cache->get_docs)) {
+		has_fts = FALSE;	
+	} else {
+		get_doc = ib_vector_get(cache->get_docs, 0);
+		fts_doc_init(&doc);
+		doc.found = TRUE;
+	}
+
+			/* Just need to fetch the Doc ID */
+			if (!has_fts) {
+				goto func_exit;
+			}
+
+		ut_a(has_fts);
+
-	if (doc_id >= cache->next_doc_id) {
-		cache->next_doc_id = doc_id + 1;
-	}
-
+func_exit:
+	if (doc_id >= cache->next_doc_id) {
+		cache->next_doc_id = doc_id + 1;
+	}
+
+	ibool		has_fts = TRUE;
-		goto func_exit;
-	}
-
-	/* We only have one FTS index per table */
-	get_doc = ib_vector_get(cache->get_docs, 0);
+		index = dict_table_get_first_index(table);
+		has_fts = FALSE;
+	} else {
+		/* We only have one FTS index per table */
+		get_doc = ib_vector_get(cache->get_docs, 0);
-	index = get_doc->index_cache->index;
+		index = get_doc->index_cache->index;
+	}
-	fts_cache_add_doc(cache, get_doc->index_cache, start_doc, doc.tokens);
+	if (has_fts) {
+		fts_cache_add_doc(cache, get_doc->index_cache,
+				  start_doc, doc.tokens);
-	if (error == DB_SUCCESS
-	    && (table->fts->cache->stopword_info.status & STOPWORD_NOT_INIT)) {
-		fts_load_stopword(table, NULL, NULL, TRUE, FALSE);
... (truncated)
```

### File: `storage/innobase/handler/ha_innodb.cc`

**Changed lines:**
```diff
-static MYSQL_THDVAR_BOOL(use_stopword, PLUGIN_VAR_OPCMDARG,
+static MYSQL_THDVAR_BOOL(ft_enable_stopword, PLUGIN_VAR_OPCMDARG,
-			  THDVAR(thd, use_stopword), FALSE);
+			  THDVAR(thd, ft_enable_stopword), FALSE);
-				  THDVAR(thd, use_stopword), FALSE);
+				  THDVAR(thd, ft_enable_stopword), FALSE);
-static MYSQL_SYSVAR_STR(fts_internal_tbl_name, fts_internal_tbl_name,
-  PLUGIN_VAR_NOCMDARG,
-  "FTS internal auxiliary table to be checked",
-  innodb_internal_table_validate, 
-  innodb_internal_table_update, NULL);
-
+static MYSQL_SYSVAR_STR(ft_aux_table, fts_internal_tbl_name,
+  PLUGIN_VAR_NOCMDARG,
+  "FTS internal auxiliary table to be checked",
+  innodb_internal_table_validate, 
+  innodb_internal_table_update, NULL);
+
+  MYSQL_SYSVAR(ft_enable_stopword),
-  MYSQL_SYSVAR(fts_internal_tbl_name),
+  MYSQL_SYSVAR(ft_aux_table),
-  MYSQL_SYSVAR(use_stopword),
```

### File: `storage/innobase/handler/handler0alter.cc`

**Changed lines:**
```diff
-	ulint		new_primary;
+	ulint		new_primary	= 0;
-	ulint		num_idx_create;
+	ulint		num_idx_create	= 0;
-		goto error;
+		goto error_exit;
-		goto error;
+		goto error_exit;
-		goto error;
+		goto error_exit;
-error:
+error_exit:
```

### File: `storage/innobase/include/sync0sync.h`

**Changed lines:**
```diff
-#define SYNC_FTS_CACHE		1100	/* FTS cache rwlock */
-#define	SYNC_DICT_OPERATION	1001	/* table create, drop, etc. reserve
+#define	SYNC_DICT_OPERATION	1010	/* table create, drop, etc. reserve
+#define SYNC_FTS_CACHE		1005	/* FTS cache rwlock */
```
