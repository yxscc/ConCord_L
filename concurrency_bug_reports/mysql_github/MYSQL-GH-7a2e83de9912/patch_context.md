# Patch Context: MYSQL-GH-7a2e83de9912

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7a2e83de9912373379638e4b712bd5039416253a

### Commit Message
```
[PATCH] WL#15524 Patch #2 TLS-safe upgrade of mgm socket to
 transporter

Post push fix.

NdbSocket::copy method duplicated the mutex pointer, leaving two objects
referring to one mutex. Typically the source will destroy its mutex,
making it unusable for target object.

Fix by use the transfer method instead.

Change-Id: I199c04b870049498463903f6358f79a38649f543
---
 storage/ndb/include/util/NdbSocket.h                       | 4 ----
 storage/ndb/src/common/transporter/TransporterRegistry.cpp | 2 +-
 2 files changed, 1 insertion(+), 5 deletions(-)
```

### File: `storage/ndb/include/util/NdbSocket.h`

**Changed lines:**
```diff
-  *
-  * NdbSocket::copy() should only be used when the original is going
-  * out of scope.
-  static NdbSocket copy(const NdbSocket &s) { return s; }
```

### File: `storage/ndb/src/common/transporter/TransporterRegistry.cpp`

**Changed lines:**
```diff
-  DBUG_RETURN(NdbSocket::copy(socket));
+  DBUG_RETURN(NdbSocket::transfer(socket));
```
