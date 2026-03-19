# Patch Context: MYSQL-GH-50eec26417f0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/50eec26417f0154da1194a2beb3a388038557a77

### Commit Message
```
[PATCH] Bug#34063709: Lack of error while revoking nonexistent
 privilege.

Followup fix for NDB synchronized privileges.

Testcase attempted to REVOKE a non-existent grant which now causes an
error. Purpose of the test statement is to check that a local and NDB
stored user can be revoked simultaneously.

Fix:
- Correct the privilege of the local user to match what is being
revoked, similar fix can be seen in other tests.

Change-Id: I4b758e5fcb886179045f5e493700628b3cd0395b
---
 mysql-test/suite/ndb/r/apply_stored_grants.result | 2 +-
 mysql-test/suite/ndb/r/distributed_grants.result  | 2 +-
 mysql-test/suite/ndb/t/apply_stored_grants.test   | 2 +-
 mysql-test/suite/ndb/t/distributed_grants.test    | 2 +-
 4 files changed, 4 insertions(+), 4 deletions(-)
```

### File: `mysql-test/suite/ndb/r/apply_stored_grants.result`

**Changed lines:**
```diff
-GRANT INSERT ON auth_test_db.t1 to local_u2@a;
+GRANT SELECT ON auth_test_db.t1 to local_u2@a;
```

### File: `mysql-test/suite/ndb/r/distributed_grants.result`

**Changed lines:**
```diff
-GRANT INSERT ON auth_test_db.t1 to local_u2@a;
+GRANT SELECT ON auth_test_db.t1 to local_u2@a;
```

### File: `mysql-test/suite/ndb/t/apply_stored_grants.test`

**Changed lines:**
```diff
-GRANT INSERT ON auth_test_db.t1 to local_u2@a;
+GRANT SELECT ON auth_test_db.t1 to local_u2@a;
```

### File: `mysql-test/suite/ndb/t/distributed_grants.test`

**Changed lines:**
```diff
-GRANT INSERT ON auth_test_db.t1 to local_u2@a;
+GRANT SELECT ON auth_test_db.t1 to local_u2@a;
```
