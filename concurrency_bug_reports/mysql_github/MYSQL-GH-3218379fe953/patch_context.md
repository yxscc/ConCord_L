# Patch Context: MYSQL-GH-3218379fe953

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3218379fe953e304d68fd8147f5dd047883c6707

### Commit Message
```
[PATCH] Bug #24961167	CONCURRENT INSERT FAILS IF TABLE DOES REBUILD

Analysis:
=========
   During alter table rebuild, InnoDB fails to apply concurrent insert log.
If the insert log record is present across the blocks then apply phase
trying to access the next block without fetching it.

Fix:
====
During virtual column parsing, check whether the record is present
across the blocks before accessing the virtual column information.

Reviewed-by: Jimmy Yang <jimmy.yang@oracle.com>
RB: 16243
---
 storage/innobase/row/row0log.cc | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `storage/innobase/row/row0log.cc`

**Changed lines:**
```diff
+			if (next_mrec + 2 > mrec_end) {
+				return(NULL);
+			}
```
