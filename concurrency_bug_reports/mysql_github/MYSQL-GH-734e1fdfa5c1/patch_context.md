# Patch Context: MYSQL-GH-734e1fdfa5c1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/734e1fdfa5c1a5e1aacb561abd624fbd49c59d99

### Commit Message
```
[PATCH] Avoid deadlock in Cluster Manager

---
 storage/ndb/src/ndbapi/TransporterFacade.cpp | 34 ++++++++++++--------
 1 file changed, 20 insertions(+), 14 deletions(-)
```

### File: `storage/ndb/src/ndbapi/TransporterFacade.cpp`

**Changed lines:**
```diff
-TransporterFacade::checkClusterMgr(NDB_TICKS currTime, 
-                                   NDB_TICKS & lastTime)
+TransporterFacade::checkClusterMgr(NDB_TICKS & lastTime)
-  if (currTime <= (lastTime + ((NDB_TICKS)100)))
-    return; /* 100 milliseconds haven't passed yet */
-  if (!theClusterMgr->is_stopped())
-  {
-    theClusterMgr->lock();
-    theTransporterRegistry->update_connections();
-    theClusterMgr->flush_send_buffers();
-    theClusterMgr->unlock();
-  }
+  theClusterMgr->lock();
+  theTransporterRegistry->update_connections();
+  theClusterMgr->flush_send_buffers();
+  theClusterMgr->unlock();
+  bool check_cluster_mgr = false;
-    checkClusterMgr(currTime, lastTime);
+    check_cluster_mgr = false;
+    if (currTime > (lastTime + ((NDB_TICKS)100)))
+      check_cluster_mgr = true; /* 100 milliseconds haven't passed yet */
-      bool stay_poll_owner = true;
+      bool stay_poll_owner = !check_cluster_mgr;
-          poll_owner = false;
+      poll_owner = stay_poll_owner;
+    }
+    if (check_cluster_mgr)
+    {
+      /**
+        We need to ensure that we're not poll owner before calling
+        checkClusterMgr to avoid ending up in a deadlock when
+        acquiring locks on Cluster Manager mutexes.
+      */
+      checkClusterMgr(lastTime);
```
