# MYSQL-GH-19b96f818163 - MySQL GitHub Commit

## Title
WL#15524 Patch #2 TLS-safe upgrade of mgm socket to transporter

- **SHA**: `19b96f818163ef098459e9e5a88f9c448b98e805`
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

Remove copy method.

Change-Id: I2cc36128c343c7bab08d96651b12946ecd87210c
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/19b96f818163ef098459e9e5a88f9c448b98e805