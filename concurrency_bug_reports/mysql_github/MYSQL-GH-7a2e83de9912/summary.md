# MYSQL-GH-7a2e83de9912 - MySQL GitHub Commit

## Title
WL#15524 Patch #2 TLS-safe upgrade of mgm socket to transporter

- **SHA**: `7a2e83de9912373379638e4b712bd5039416253a`
- **Author**: Mauritz Sundell
- **Date**: 2023-08-04T19:28:05.000+02:00
- **Bug ID**: N/A
- **Search Query**: mutex

## Commit Message
```
WL#15524 Patch #2 TLS-safe upgrade of mgm socket to transporter

Post push fix.

NdbSocket::copy method duplicated the mutex pointer, leaving two objects
referring to one mutex. Typically the source will destroy its mutex,
making it unusable for target object.

Fix by use the transfer method instead.

Change-Id: I199c04b870049498463903f6358f79a38649f543
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/7a2e83de9912373379638e4b712bd5039416253a