# Patch Context: MYSQL-GH-19b96f818163

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/19b96f818163ef098459e9e5a88f9c448b98e805

### Commit Message
```
[PATCH] WL#15524 Patch #2 TLS-safe upgrade of mgm socket to
 transporter

Post push fix.

NdbSocket::copy method duplicated the mutex pointer, leaving two objects
referring to one mutex. Typically the source will destroy its mutex,
making it unusable for target object.

Remove copy method.

Change-Id: I2cc36128c343c7bab08d96651b12946ecd87210c
---
 storage/ndb/include/util/NdbSocket.h | 4 ----
 1 file changed, 4 deletions(-)
```

### File: `storage/ndb/include/util/NdbSocket.h`

**Changed lines:**
```diff
-  *
-  * NdbSocket::copy() should only be used when the original is going
-  * out of scope.
-  static NdbSocket copy(const NdbSocket &s) { return s; }
```
