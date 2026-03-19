# Patch Context: MYSQL-GH-f1091a39a408

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f1091a39a4083278c3b91b3f2693b08d37c26b0d

### Commit Message
```
[PATCH] Bug#26166852 TSAN: DATA RACE IN CLEANUP_INSTRUMENTS

TSAN reports cleanup/shutdown of performance schema.

Fix: use std::atomic<pointer> rather than raw pointer for
global_instr_class_memory_array

Change-Id: I2d0ec2633a35ab8813018c5c7dd8ee4e09c34cd5
---
 storage/perfschema/pfs_instr.cc | 6 +++---
 storage/perfschema/pfs_instr.h  | 3 ++-
 2 files changed, 5 insertions(+), 4 deletions(-)
```

### File: `storage/perfschema/pfs_instr.cc`

**Changed lines:**
```diff
-PFS_memory_stat *global_instr_class_memory_array = NULL;
+std::atomic<PFS_memory_stat*> global_instr_class_memory_array{nullptr};
-    if (unlikely(global_instr_class_memory_array == NULL))
+    if (unlikely(global_instr_class_memory_array.load() == nullptr))
-  global_instr_class_memory_array = NULL;
+  global_instr_class_memory_array = nullptr;
```

### File: `storage/perfschema/pfs_instr.h`

**Changed lines:**
```diff
+#include <atomic>
-extern PFS_memory_stat *global_instr_class_memory_array;
+extern std::atomic<PFS_memory_stat*> global_instr_class_memory_array;
```
