# Patch Context: MYSQL-GH-418a6a8da8ac

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/418a6a8da8ac613c9156285815ab310be664c7d5

### Commit Message
```
[PATCH] WL#15440 MySQL REST Service (MRS) - Umbrella WL

Post-push fix: adding a proper synchronization to db_object/modify_fields.inc

When the fields definitions are modified using this script the intention
is that this is an atomic change. There are several SQL statements there
so they should be wrapped inside a transaction so that MRS did not see
a partial change which leads to a random test failures.

Change-Id: I1313a2607060836c6c342354c5be699b25722973
---
 .../suite/router/include/mrs/db_object/modify_fields.inc      | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `mysql-test/suite/router/include/mrs/db_object/modify_fields.inc`

**Changed lines:**
```diff
+START TRANSACTION;
+
+COMMIT;
+
```
