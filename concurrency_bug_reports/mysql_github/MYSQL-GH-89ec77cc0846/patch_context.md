# Patch Context: MYSQL-GH-89ec77cc0846

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/89ec77cc08467417355925f61fec71526f75fc42

### Commit Message
```
[PATCH] Bug#30406657 IMPROVE USABILITY OF AUTOMATIC SYNCHRONIZATION

Post push fix: Update the result files of the ndb_basic_3rpl and
ndb_basic_4rpl tests. The change is due to the addition of the
ndb_metadata_sync system variable

Change-Id: I75ae91d92b83923d08dacec6e7be5cb1790bab0b
---
 mysql-test/suite/ndb/r/ndb_basic_3rpl.result | 1 +
 mysql-test/suite/ndb/r/ndb_basic_4rpl.result | 1 +
 2 files changed, 2 insertions(+)
```

### File: `mysql-test/suite/ndb/r/ndb_basic_3rpl.result`

**Changed lines:**
```diff
+ndb_metadata_sync	#
```

### File: `mysql-test/suite/ndb/r/ndb_basic_4rpl.result`

**Changed lines:**
```diff
+ndb_metadata_sync	#
```
