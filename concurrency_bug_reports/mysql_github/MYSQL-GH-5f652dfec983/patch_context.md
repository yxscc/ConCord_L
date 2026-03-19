# Patch Context: MYSQL-GH-5f652dfec983

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/5f652dfec983e5b3665a3bbc2c1c4d6f828ca327

### Commit Message
```
[PATCH] Bug #26299705	ASSERTION FAILURE: TRX0I_S.CC:1003 FOR
 FETCH_DATA_INTO_CACHE_LOW

Problem:
=======
	Race condition while checking the transaction state without
transaction mutex for information schema query.

Solution:
========
	Access the state after taking transaction mutex.

Reviewed-by: Bin Su <bin.x.su@oracle.com>
---
 storage/innobase/trx/trx0i_s.cc | 12 ++++++++++--
 1 file changed, 10 insertions(+), 2 deletions(-)
```

### File: `storage/innobase/trx/trx0i_s.cc`

**Changed lines:**
```diff
-	const trx_t*		trx;
-	bool			rw_trx_list = trx_list == &trx_sys->rw_trx_list;
+	trx_t*		trx;
+	bool		rw_trx_list = trx_list == &trx_sys->rw_trx_list;
+		trx_mutex_enter(trx);
+
+			trx_mutex_exit(trx);
+			trx_mutex_exit(trx);
+			trx_mutex_exit(trx);
+			trx_mutex_exit(trx);
+
+		trx_mutex_exit(trx);
```
