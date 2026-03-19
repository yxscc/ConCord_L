# Patch Context: MYSQL-GH-6355f596a9db

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6355f596a9db7cfd2c3383929afe0e3034ed959e

### Commit Message
```
[PATCH] Bug#38032649 - passthrough_db_user.test toggles on PB2

Description
===========
The test fails with the following output:

  CURRENT_TEST: router.passthrough_db_user
  mysqltest: At line 302: Command "$MRS_CLIENT_ARGS
  --path /svc/db/tbl
  --session-file $MYSQL_TMP_DIR/user1_session.dat --expected-status TooManyRequests" failed.

  Output from before failure:
  Request: GET /svc/db/tbl
  Status: Internal Error(500)
  Header: Date  ->  Wed, 07 May 2025 08:00:01 GMT
  Header: Access-Control-Allow-Methods  ->  GET, POST, PUT, DELETE, OPTIONS
  Header: Content-Type  ->  application/problem+json
  Header: Content-Length  ->  41
  Body: {"message":"Internal Error","status":500}
  FAILED

Fix
===
The test and router were running out of sync. The most problematic part
was background execution of 'mrs_client' applications.

Added different synchronization points.

Change-Id: I9da1ccadabba345aabce6bcdae7dea5e50233178
---
 .../suite/router/r/passthrough_db_user.result |  62 +++++++++
 .../suite/router/t/passthrough_db_user.test   | 118 +++++++++++++++---
 2 files changed, 166 insertions(+), 14 deletions(-)
```

### File: `mysql-test/suite/router/r/passthrough_db_user.result`

**Changed lines:**
```diff
+
+
+## I. Verify that authentication for registered and uregistered users when passthroughDbUser is activated.
+#
+# 1. Registred users authentication is succesfful.
+# 2. Unregistered users authentication fails.
+# 3. Verify that MRS allocates few MySQL sessions for each session.
+#
+## II. Verify that access to db-objects is derived from MySQL account.
+#
+# 1. Verify user with full access.
+# 2. Verify user which has limited access.
+#
+## III. Configuration changes in DB and MRS metadata
+#
+# 1. Change user1 password, and check if new password is used.
+# 2. Allow unregistered users and verfiy 'user3' (previously failing)
+#    can login.
+#
+## IV. Verify passthrough cache limits
+#
+# 1. Verify that user session can't allocate more MySQL sessions than configured (7).
+# 2. Verify that logout removes all allocated MySQL sessions
+# 3. Verify that session create for the same user share the same MySQL Session pool
+#    (allocating more session than configured limit causes authentication failure).
+# 4. Logout one session for user1, causes that new authentication for this user
+#    is successful (went down below limit)
+# 5. Logout of all sessions for user1, causes that all MySQL Sessions are deallocated.
+#
+## V. Other tests.
+#
+# 1. Verify that we can use JWT token/session with passthrough.
+# 2. Verify that after changing passthrough parameters, MRS applies those.
+#
+#
+# I.1
+#
+# I.2
+#
+# I.4
+#
+# II.1
+#
+# II.2
+#
+# III.1
+#
+# III.2
+#
+# IV.1
... (truncated)
```

### File: `mysql-test/suite/router/t/passthrough_db_user.test`

**Changed lines:**
```diff
-# expose endpoints for db1 
+# expose endpoints for db1
+## Test starts here
+--echo
+--echo
+--echo ## I. Verify that authentication for registered and uregistered users when passthroughDbUser is activated.
+--echo #
+--echo # 1. Registred users authentication is succesfful.
+--echo # 2. Unregistered users authentication fails.
+--echo # 3. Verify that MRS allocates few MySQL sessions for each session.
+--echo #
+--echo ## II. Verify that access to db-objects is derived from MySQL account.
+--echo #
+--echo # 1. Verify user with full access.
+--echo # 2. Verify user which has limited access.
+--echo #
+--echo ## III. Configuration changes in DB and MRS metadata
+--echo #
+--echo # 1. Change user1 password, and check if new password is used.
+--echo # 2. Allow unregistered users and verfiy 'user3' (previously failing)
+--echo #    can login.
+--echo #
+--echo ## IV. Verify passthrough cache limits
+--echo #
+--echo # 1. Verify that user session can't allocate more MySQL sessions than configured (7).
+--echo # 2. Verify that logout removes all allocated MySQL sessions
+--echo # 3. Verify that session create for the same user share the same MySQL Session pool
+--echo #    (allocating more session than configured limit causes authentication failure).
+--echo # 4. Logout one session for user1, causes that new authentication for this user
+--echo #    is successful (went down below limit)
+--echo # 5. Logout of all sessions for user1, causes that all MySQL Sessions are deallocated.
+--echo #
+--echo ## V. Other tests.
+--echo #
+--echo # 1. Verify that we can use JWT token/session with passthrough.
+--echo # 2. Verify that after changing passthrough parameters, MRS applies those.
+--echo #
+
+--echo #
+--echo # I.1
+
+--echo #
+--echo # I.2
-  --expected-status 401
+  --expected-status Unauthorized
+
+--echo #
+--echo # I.4
+--let $wait_condition=SELECT COUNT(*)=4 FROM performance_schema.processlist WHERE user='user1';
+--source include/wait_condition_or_abort.inc
... (truncated)
```
