# Patch Context: MYSQL-GH-f3bf0af289cb

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f3bf0af289cb08a4c062e82205b215e59db723a2

### Commit Message
```
[PATCH] WL#12172 Schema distribution synchronization of tablespaces
 and logfile groups

- Post push fix: Fix whitespace issues

Change-Id: Ib8954bb3c3f2f2d674f7311b718ad377fc6c3c6c
---
 sql/ha_ndbcluster_binlog.cc | 16 ++++++++--------
 1 file changed, 8 insertions(+), 8 deletions(-)
```

### File: `sql/ha_ndbcluster_binlog.cc`

**Changed lines:**
```diff
-	 // exists a possibility that the object ids and versions match
-	 // but there's a mismatch in the list of undo files assigned to
-	 // the logfile group. Thus, the list of files assigned to the
-	 // logfile group in NDB Dictionary and DD are compared as an
-	 // additional check. This also protects us from the corner case
-	 // that's possible after an initial cluster restart. In such
-	 // cases, it's possible the ids and versions match even though
-	 // they are entirely different objects
+        // exists a possibility that the object ids and versions match
+        // but there's a mismatch in the list of undo files assigned to
+        // the logfile group. Thus, the list of files assigned to the
+        // logfile group in NDB Dictionary and DD are compared as an
+        // additional check. This also protects us from the corner case
+        // that's possible after an initial cluster restart. In such
+        // cases, it's possible the ids and versions match even though
+        // they are entirely different objects
```
