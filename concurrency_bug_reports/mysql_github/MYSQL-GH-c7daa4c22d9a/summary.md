# MYSQL-GH-c7daa4c22d9a - MySQL GitHub Commit

## Title
Bug#37843248 - router.inherit_options toggles at PB2

- **SHA**: `c7daa4c22d9a88638d3a03592c9bfcf1d8c05ac1`
- **Author**: Lukasz Kotula
- **Date**: 2025-04-17T09:34:15.000+02:00
- **Bug ID**: 37843248
- **Search Query**: synchronization fix

## Commit Message
```
Bug#37843248 - router.inherit_options toggles at PB2

Description
===========
The tests uses 'wait_object.inc' script which shouln't
be used for test/router synchronization.

Fix
===
Call to 'wait_object.inc' was replaced with
`wait_mrs_read_metadata.inc`.

Change-Id: Ia84f883a1260731a7ae7f411d5e0cf338aaeeda5
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/c7daa4c22d9a88638d3a03592c9bfcf1d8c05ac1
- MySQL Bug: https://bugs.mysql.com/bug.php?id=37843248