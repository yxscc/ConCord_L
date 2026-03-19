# Patch Context: MYSQL-GH-5f85659e51d3

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/5f85659e51d3f5773e21a082ff0e9f93d35f0b26

### Commit Message
```
[PATCH] Bug#13997024 - SEGV IN SYNC_ARRAY_CELL_PRINT PRINTING OUT
 LONG SEMAPHORE WAIT DATA

Fix a race condition. The cell can be freed while it is being printed.

rb#1822 Approved by Marko.
---
 storage/innobase/sync/sync0arr.cc | 8 ++++++--
 1 file changed, 6 insertions(+), 2 deletions(-)
```

### File: `storage/innobase/sync/sync0arr.cc`

**Changed lines:**
```diff
-Copyright (c) 1995, 2011, Oracle and/or its affiliates. All Rights Reserved.
+Copyright (c) 1995, 2013, Oracle and/or its affiliates. All Rights Reserved.
-	ib_mutex_t		mutex;		/*!< possible database mutex
+	ib_mutex_t	mutex;		/*!< possible database mutex
+		sync_array_enter(arr);
+
+
+		sync_array_exit(arr);
```
