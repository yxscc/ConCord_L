# MYSQL-GH-3bf25a7d3a90 - MySQL GitHub Commit

## Title
Bug#35509371 - Freed memory read in I_S.PROCESSLIST due to Race Condition with concurrent EVENT

- **SHA**: `3bf25a7d3a90e49a47a2b48ca8aaeb03f927b49e`
- **Author**: Praveenkumar Hulakund
- **Date**: 2024-03-11T10:47:56.000+05:30
- **Bug ID**: 35509371
- **Search Query**: race condition

## Commit Message
```
Bug#35509371 - Freed memory read in I_S.PROCESSLIST due to Race Condition with concurrent EVENT

Executing INFORMATION_SCHEMA.PROCESSLIST resulted in a reported
issue while copying the user name from THD::security_context to
the row buffer.

While populating a row for a connection/session, the username,
host and IP information are copied from THD::Security_context.
THD::Security_context holds information describing the
authenticated user.

Stored Programs and views allow specifying DEFINER clause to
utilize the definer's Security_context for execution. While
executing a query, THD::security_context is switched from default to
a definer's security_context. Switching security_context is not
guarded with a mutex for now. This leads to a race condition,
especially when concurrently populating the INFORMATION_SCHEMA.
PROCESSLIST table.

To address race condition within I_S.PROCESSLIST with security_context
switches, now security_context switch is guarded with a mutex.
Please note that, this approach addresses only the specific
race condition arising from concurrent thread switchig context
and I_S.PROCESSLIST execution. It does not comprehensively
secure access to the security_context by employing mutexes for
all read/write operations.

Change-Id: Ida1512a17109853438a180322fd1f88cfd75ddfa
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3bf25a7d3a90e49a47a2b48ca8aaeb03f927b49e
- MySQL Bug: https://bugs.mysql.com/bug.php?id=35509371