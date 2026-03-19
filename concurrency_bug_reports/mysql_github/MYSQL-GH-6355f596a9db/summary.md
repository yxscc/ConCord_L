# MYSQL-GH-6355f596a9db - MySQL GitHub Commit

## Title
Bug#38032649 - passthrough_db_user.test toggles on PB2

- **SHA**: `6355f596a9db7cfd2c3383929afe0e3034ed959e`
- **Author**: Lukasz Kotula
- **Date**: 2025-06-04T13:55:59.000+02:00
- **Bug ID**: 38032649
- **Search Query**: synchronization fix

## Commit Message
```
Bug#38032649 - passthrough_db_user.test toggles on PB2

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
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/6355f596a9db7cfd2c3383929afe0e3034ed959e
- MySQL Bug: https://bugs.mysql.com/bug.php?id=38032649