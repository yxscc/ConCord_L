# Patch Context: MYSQL-GH-31800872bce2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/31800872bce2e4621f0a81949b0f4a5a348f09c1

### Commit Message
```
[PATCH] Bug#37329988 Debug Sync Facility documentation isn't linked
 properly

In the doxygen documentation:
- the page PAGE_THREAD_SYNCHRONIZATION.html links to itself
- the documentation for DEBUG_SYNC exists but is hard to find.

This fix creates a proper doxygen page for the DEBUG_SYNC utility,
and adds it to the doxygen table of content.

The PAGE_THREAD_SYNCHRONIZATION.html page from the MTR manual
now refers to the DEBUG_SYNC page, as originally intended.

Change-Id: Id16d7a3925e945a2529b42bb58f93a057f35274d
---
 mysql-test/mysql-test-run.dox |  4 +---
 sql/debug_sync.cc             | 23 +++++++++++++----------
 sql/mysqld.cc                 |  1 +
 3 files changed, 15 insertions(+), 13 deletions(-)
```

### File: `mysql-test/mysql-test-run.dox`

**Changed lines:**
```diff
-  synchronization points,
-  see [MySQL Source Code Documentation: Thread Synchronization]
-  (https://dev.mysql.com/doc/dev/mysql-server/latest/PAGE_THREAD_SYNCHRONIZATION.html).
+  synchronization points, see @ref PAGE_DEBUG_SYNC.
```

### File: `sql/debug_sync.cc`

**Changed lines:**
```diff
-  == Debug Sync Facility ==
+  @page PAGE_DEBUG_SYNC Debug Sync Facility
+
+  @section DEBUG_SYNC_INTRO Introduction
-  === Formal Syntax ===
+  @section DEBUG_SYNC_SYNTAX Formal Syntax
-  === Activation/Deactivation ===
+  @section DEBUG_SYNC_ACTIVATION Activation/Deactivation
-  === Implementation ===
+  @section DEBUG_SYNC_IMPL Implementation
-  === A typical synchronization pattern ===
+  @section DEBUG_SYNC_PATTERN A typical synchronization pattern
+@verbatim
+@endverbatim
+@verbatim
+@endverbatim
-  === Co-work with the DBUG facility ===
+  @section DEBUG_SYNC_CO_WORK Co-work with the DBUG facility
-  === Further reading ===
-
-  For a discussion of other methods to synchronize threads see
-  http://forge.mysql.com/wiki/MySQL_Internals_Test_Synchronization
+  @section DEBUG_SYNC_FURTHER Further reading
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
+  - @subpage PAGE_DEBUG_SYNC
```
