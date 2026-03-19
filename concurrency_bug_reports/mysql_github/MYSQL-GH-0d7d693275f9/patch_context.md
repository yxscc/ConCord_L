# Patch Context: MYSQL-GH-0d7d693275f9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0d7d693275f966bab6ef267b07c89110e8c4b8fb

### Commit Message
```
[PATCH] Bug #17637970 	ASSERT IN READ_IDENTIFIER

Issue:
       There was a race condition between threas where one thread having
       digest data of a statement to be computed to report to PS tables
       is being modified by other thread collecting statistics for a
       different statement. Other thread start using the buffers which is
       used by previous thread therefore corrupting data of previous thread.

Fix:
       Fix is to make sure that the first thread, which is computing digest
       for a statement, uses the corrct data buffer which is not corrupted
       by some other thread.
---
 storage/perfschema/pfs.cc                     |  5 ++
 storage/perfschema/table_events_statements.cc | 83 +++++++++++++++++--
 storage/perfschema/table_events_statements.h  | 13 ++-
 3 files changed, 91 insertions(+), 10 deletions(-)
```

### File: `storage/perfschema/pfs.cc`

**Changed lines:**
```diff
+      pfs_thread->m_stmt_lock.allocated_to_dirty();
+      pfs_thread->m_stmt_lock.dirty_to_allocated();
+      thread->m_stmt_lock.allocated_to_dirty();
+
+      thread->m_stmt_lock.dirty_to_allocated();
```

### File: `storage/perfschema/table_events_statements.cc`

**Changed lines:**
```diff
-void table_events_statements_common::make_row(PFS_events_statements *statement)
+void table_events_statements_common::make_row_part_1(PFS_events_statements *statement,
+                                                     PSI_digest_storage *digest)
-    Filling up statement digest information.
+    Making a copy of digest storage.
-  PSI_digest_storage *digest= & statement->m_digest_storage;
+  digest_copy(digest, & statement->m_digest_storage);
+
+  m_row_exists= true;
+  return;
+}
+
+void table_events_statements_common::make_row_part_2(PSI_digest_storage *digest)
+{
+  /*
+    Filling up statement digest information.
+  */
-  m_row_exists= true;
-    make_row(statement);
+    make_row(pfs_thread, statement);
-  make_row(statement);
+  make_row(pfs_thread, statement);
+void table_events_statements_current::make_row(PFS_thread *pfs_thread,
+                                               PFS_events_statements *statement)
+{
+  PSI_digest_storage digest;
+  pfs_lock lock;
+  pfs_lock stmt_lock;
+
+  digest_reset(&digest);
+  /* Protect this reader against thread termination. */
+  pfs_thread->m_lock.begin_optimistic_lock(&lock);
+  /* Protect this reader against writing on statement information. */
+  pfs_thread->m_stmt_lock.begin_optimistic_lock(&stmt_lock);
+
+  table_events_statements_common::make_row_part_1(statement, &digest);
+
+  if (!pfs_thread->m_stmt_lock.end_optimistic_lock(&stmt_lock) ||
+      !pfs_thread->m_lock.end_optimistic_lock(&lock))
+  {
+    m_row_exists= false;
+    return;
+  }
+  table_events_statements_common::make_row_part_2(&digest);
+  return;
+}
+
-      make_row(statement);
+      make_row(pfs_thread, statement);
-  make_row(statement);
... (truncated)
```

### File: `storage/perfschema/table_events_statements.h`

**Changed lines:**
```diff
-/* Copyright (c) 2010, 2011, Oracle and/or its affiliates. All rights reserved.
+/* Copyright (c) 2010, 2013, Oracle and/or its affiliates. All rights reserved.
-  void make_row(PFS_events_statements *statement);
+  void make_row_part_1(PFS_events_statements *statement,
+                       PSI_digest_storage *digest);
+
+  void make_row_part_2(PSI_digest_storage *digest);
+  void make_row(PFS_thread* pfs_thread, PFS_events_statements *statement);
+
+  void make_row(PFS_thread* pfs_thread, PFS_events_statements *statement);
+
+  void make_row(PFS_events_statements *statement);
+
```
