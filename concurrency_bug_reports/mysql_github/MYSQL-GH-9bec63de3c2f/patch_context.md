# Patch Context: MYSQL-GH-9bec63de3c2f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9bec63de3c2f5fcb7dcdf5bee62f15b374ebd423

### Commit Message
```
[PATCH] Recommit after resolving merge conflicts:

spj-svs: Fixed mutex / mt concurrency problem when receiving fragment data.

Ensure that the class NdbQueryImpl member fields m_pendingFrags & m_finalBatchFrags
are only accessed when the PollGuard mutex is locked.
---
 storage/ndb/src/ndbapi/NdbQueryOperation.cpp  | 45 +++++++++++++------
 .../ndb/src/ndbapi/NdbQueryOperationImpl.hpp  |  8 ++--
 2 files changed, 36 insertions(+), 17 deletions(-)
```

### File: `storage/ndb/src/ndbapi/NdbQueryOperation.cpp`

**Changed lines:**
```diff
-    assert (m_state==Executing);
+        assert (m_state==Executing);
-
+/*
+  ::incrementPendingFrags() is intended to be called when receiving signals only.
+  The PollGuard mutex is then set and the shared 'm_pendingFrags' can safely be updated.
+*/
-  assert(m_pendingFrags < 1<<15); // Check against underflow.
+  assert(m_pendingFrags < 1<<15);            // Check against underflow.
+  assert(m_pendingFrags <= m_rootFragCount); // .... and overflow
+
-  assert (m_pendingFrags==0);
-
-      m_pendingFrags = m_rootFragCount 
+      m_rootFragCount
-      m_pendingFrags = m_rootFragCount 
+      m_rootFragCount
-    m_pendingFrags = m_rootFragCount = 1;
+    m_rootFragCount = 1;
-                                              m_pendingFrags, 
+                                              m_rootFragCount, 
-            || (error = m_fullFrags.prepare(m_pendingFrags)) != 0) {
+            || (error = m_fullFrags.prepare(m_rootFragCount)) != 0) {
+  assert (m_pendingFrags==0);
-int doSend()
+int doSend()    Send serialized queryTree and parameters encapsulated in 
+                either a SCAN_TABREQ or TCKEYREQ to TC.
+
+NOTE:           The TransporterFacade mutex is already set by callee.
+  assert (m_pendingFrags==0);
+  m_pendingFrags = m_rootFragCount;
+
-  m_pendingFrags++;
-  assert(m_pendingFrags <= getRootFragCount());
-
+  m_pendingFrags++;
+  assert(m_pendingFrags <= getRootFragCount());
+
+/*
+  This method is called with the PollGuard mutex held on the transporter.
+*/
+/*
+  This method is always called with PollGuard mutex held on the transporter.
+  (As m_pendingFrags is accessed both from API sender and receiver)
+*/
```

### File: `storage/ndb/src/ndbapi/NdbQueryOperationImpl.hpp`

**Changed lines:**
```diff
-  /** Number of root fragments not yet completed within the current batch.*/
-  Uint32 m_pendingFrags;
+  /** Number of root fragments not yet completed within the current batch.
+   *  Only access w/ PollGuard mutex as it is also updated by receiver threa 
+   */
+  Uint32 m_pendingFrags;  // BEWARE: protect with PollGuard mutex
-  Uint32 m_finalBatchFrags;
+  Uint32 m_finalBatchFrags; // BEWARE: protect with PollGuard mutex
```
