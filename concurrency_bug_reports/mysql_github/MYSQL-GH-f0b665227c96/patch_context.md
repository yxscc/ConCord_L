# Patch Context: MYSQL-GH-f0b665227c96

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/f0b665227c961fb6d761d5fc7b64abdf2452d6ff

### Commit Message
```
[PATCH] Bug#37163647 SR recovery issues

Backport to 7.6

Test

testSystemRestart is extended with a new test GCPSaveLagLcpSR
which exercises a multi-NG system with :
 - All nodes but one suffering GCP_SAVE lag
 - A subsequent LCP being triggered
 - A subsequent System Restart

This exposes the problem mentioned in the bug
with CopyGCIReq copying state which leads to
the SR being unrecoverable.

The symptom is that the SR does not complete.

Problem

The DIH block in the Master/President role controls
the GCP_SAVE and COPY_GCI protocols.

The GCP_SAVE protocol results in updates to each
participating node's lastCommittedGCI metadata,
and the COPY_GCI protocol propagates this information
to all nodes.

System Restart code effectively assumes that :
 - The newestRestorableGCI is the max of the stored
   per-node lastCommittedGCIs
 - The max of the lastCommittedGCIs is restorable

The recoverability-robustness of the system is improved
by moving the checks of these assumptions back from
the distributed System Restart phase to the CopyGCIREQ
propagation phase where a live President instructs each
node to write new state to disk.

Improvement 1

If there is some logic problem that could threaten
future recoverability of the cluster, it causes the
President to halt immediately.

While this can cause an immediate service outage, it
surfaces + avoids the risk of unrecoverability.

The situation where a non recoverable set of GCI info is
distributed should be rare.  However if a running cluster is
upgraded to a version containing these checks then there is a
chance that a new version President will fail as a result of
inheriting inconsistent data from the previous old version
President.

This scenario is risky as it is in precisely this situation that
it is possible that the cluster is not SR recoverable, so we do
not want to risk needing an SR.

For this reason, as part of Master GCP takeover, all nodes will
align their inherited GCI info to ensure that it does not result
i
```

### File: `storage/ndb/src/kernel/blocks/dbdih/Dbdih.hpp`

**Changed lines:**
```diff
+  void validateCopyGci(Signal *);
+  void upgradeAlignCopyGci();
+      NdbNodeBitmask m_saveConfNodes;
```

### File: `storage/ndb/src/kernel/blocks/dbdih/DbdihMain.cpp`

**Changed lines:**
```diff
+
+  /**
+   * We are more strict than older versions, align inherited
+   * info at Master takeover before the info has a chance
+   * to be checked if we become new Master
+   */
+  upgradeAlignCopyGci();
+
+      m_gcp_save.m_master.m_saveConfNodes.clear();
+  m_gcp_save.m_master.m_saveConfNodes.clear();
+  /* Master */
-  SYSFILE->lastCompletedGCI[saveConf->nodeId] = saveConf->gci;  
+
+  /* Record CONF received in this round */
+  ndbrequire(!m_gcp_save.m_master.m_saveConfNodes.get(saveConf->nodeId));
+  m_gcp_save.m_master.m_saveConfNodes.set(saveConf->nodeId);
+
+  ndbrequire(!m_gcp_save.m_master.m_saveConfNodes.get(saveRef->nodeId));
+
+  /**
+   * Set lastCompletedGci values for all CONFed participants in
+   * the GCP Save round atomically with the newestRestorableGci
+   * now.
+   * This avoids any intermediate CopyGCIReq rounds propagating
+   * transition states prior to a GCI being fully restorable.
+   */
+  {
+    Uint32 participant = 0;
+    while ((participant = m_gcp_save.m_master.m_saveConfNodes.find_next(
+                participant + 1)) != BitmaskImpl::NotFound) {
+      SYSFILE->lastCompletedGCI[participant] = m_gcp_save.m_gci;
+    }
+    m_gcp_save.m_master.m_saveConfNodes.clear();
+  }
-void Dbdih::copyGciLab(Signal* signal, CopyGCIReq::CopyReason reason) 
+void Dbdih::validateCopyGci(Signal *signal) {
+  jam();
+  /**
+   * Before we (Master) copy our GCI info to all other
+   * nodes, let's check it for sanity
+   */
+  bool newestRestorableGCIIsMax = true;
+  const Uint32 newestRestorableGCI = SYSFILE->newestRestorableGCI;
+
+  for (Uint32 i = 0; i < MAX_NDB_NODES; i++) {
+    const Uint32 nodeLastCompletedGci = SYSFILE->lastCompletedGCI[i];
+
+    if (nodeLastCompletedGci > newestRestorableGCI) {
+      jam();
+      newestRestorableGCIIsMax = false;
... (truncated)
```

### File: `storage/ndb/test/ndbapi/testSystemRestart.cpp`

**Changed lines:**
```diff
+int checkMultipleNGs(NDBT_Context *ctx, NDBT_Step *step) {
+  NdbRestarter restarter;
+
+  if (restarter.getNumNodeGroups() < 2) {
+    g_err << "Need multiple nodegroups for test" << endl;
+    return NDBT_SKIPPED;
+  }
+
+  return NDBT_OK;
+}
+
+int runGCPSaveLagLcpSR(NDBT_Context *ctx, NDBT_Step *step) {
+  /**
+   * Test behaviour with sequence :
+   *    Multiple nodegroups
+   *    GCP Save stalled on every node except one
+   *    ...
+   *    LCP triggered
+   *    ...
+   *    System failure
+   *    System restart
+   *
+   * This exercises code which copies the DIH 'recoverable GCI'
+   * metadata around the system.
+   * A partially complete GCP is not yet restorable - the execution
+   * of an LCP should not cause a subsequent SR to attempt to
+   * restore it.
+   */
+  NdbRestarter restarter;
+
+  const Uint32 startLcpDelaySecs = 10;
+  const Uint32 postLcpDelaySecs = 5;
+  const Uint32 stallGCPSaveEICode = 7237;
+
+  const int node = restarter.getNode(NdbRestarter::NS_RANDOM);
+
+  /* Inject error on all nodes other than the node */
+  g_err << "Injecting error " << stallGCPSaveEICode
+        << " to stall GCP_SAVE on all nodes "
+        << " other than " << node << endl;
+  if (restarter.insertErrorInAllNodes(stallGCPSaveEICode) != 0) {
+    g_err << "Error inserting error in all" << endl;
+    restarter.insertErrorInAllNodes(0);
+    return NDBT_FAILED;
+  }
+  if (restarter.insertErrorInNode(node, 0) != 0) {
+    g_err << "Error clearing error in node " << node << endl;
+    restarter.insertErrorInAllNodes(0);
+    return NDBT_FAILED;
+  }
... (truncated)
```

### File: `storage/ndb/test/run-test/daily-devel--07-tests.txt`

**Changed lines:**
```diff
+
+cmd: testSystemRestart
+args: -n GCPSaveLagLcpSR T1
+max-time: 240
```

### File: `storage/ndb/test/src/NdbRestarter.cpp`

**Changed lines:**
```diff
+  int n_groups = 0;
+      n_groups++;
-  return 0;
+  return n_groups;
```
