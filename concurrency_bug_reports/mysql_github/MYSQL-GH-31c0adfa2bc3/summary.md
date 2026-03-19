# MYSQL-GH-31c0adfa2bc3 - MySQL GitHub Commit

## Title
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

- **SHA**: `31c0adfa2bc3c3891ad49041e261c86ca486ebd6`
- **Author**: Sivert Sørumgård
- **Date**: 2024-03-05T14:42:37.000+01:00
- **Bug ID**: 34930219
- **Search Query**: synchronization fix

## Commit Message
```
Bug#34930219 Missing synchronization of access to THD::m_protocol causing SIGSEGV

A stack allocated protocol instance was popped while i_s.processlist was
about to check whether the client connection was still alive. When the
protocol instance went out of scope, the call to connection_alive() accessed
an invalid pointer, causing SIGSEGV.

The fix is to cache the return value from the current protocol's
connection_alive() method when pushing, popping or getting the protocol.
This might leave results that are slightly out of sync with reality, but
a better synchronization is likely to cause performance degradation.

Change-Id: I3d512fadaa0df145af3f25d4cc03fa20143c5310
(cherry picked from commit 99c1919e0596bb6fe0292e602299e6da880fa352)
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/31c0adfa2bc3c3891ad49041e261c86ca486ebd6
- MySQL Bug: https://bugs.mysql.com/bug.php?id=34930219