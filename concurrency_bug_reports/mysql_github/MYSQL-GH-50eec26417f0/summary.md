# MYSQL-GH-50eec26417f0 - MySQL GitHub Commit

## Title
Bug#34063709: Lack of error while revoking nonexistent privilege.

- **SHA**: `50eec26417f0154da1194a2beb3a388038557a77`
- **Author**: Magnus Blåudd
- **Date**: 2023-10-10T09:20:33.000+02:00
- **Bug ID**: 34063709
- **Search Query**: synchronization fix

## Commit Message
```
Bug#34063709: Lack of error while revoking nonexistent privilege.

Followup fix for NDB synchronized privileges.

Testcase attempted to REVOKE a non-existent grant which now causes an
error. Purpose of the test statement is to check that a local and NDB
stored user can be revoked simultaneously.

Fix:
- Correct the privilege of the local user to match what is being
revoked, similar fix can be seen in other tests.

Change-Id: I4b758e5fcb886179045f5e493700628b3cd0395b
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/50eec26417f0154da1194a2beb3a388038557a77
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34063709