# Patch Context: MYSQL-GH-b9fd2e639750

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b9fd2e639750e3ce41333011af9f11cb5f32f7c5

### Commit Message
```
[PATCH] Bug #27158030	INNODB ONLINE ALTER CRASHES WITH CONCURRENT
 DML

PROBLEM
-------
Missing end of log check before accessing
log to determine the length of virtual column.

Fix
---
Check the the end of log record before
accessing the log.

[#rb 18665 Reveiwed by Jimmy ]
---
 storage/innobase/row/row0log.cc | 5 +++++
 1 file changed, 5 insertions(+)
```

### File: `storage/innobase/row/row0log.cc`

**Changed lines:**
```diff
+
+			if (next_mrec + 2 > mrec_end) {
+				return(NULL);
+			}
+
```
