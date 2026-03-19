# Patch Context: MYSQL-GH-d8695b8dc9a7

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d8695b8dc9a74c443027842c15ccb10a61be58fe

### Commit Message
```
[PATCH] Revert "Bug#20575424 DATA RACE FOR
 NDBEVENTBUFFER::M_TOTAL_BUCKETS"

This reverts commit 5290225eb4ca80fa0a30345edf8a98fe7bfaacc5.
---
 storage/ndb/src/ndbapi/Ndb.cpp                |   3 -
 storage/ndb/src/ndbapi/NdbDictionaryImpl.cpp  |  46 ++++---
 storage/ndb/src/ndbapi/NdbDictionaryImpl.hpp  |   7 +-
 .../ndb/src/ndbapi/NdbEventOperationImpl.cpp  | 117 ++++--------------
 .../ndb/src/ndbapi/NdbEventOperationImpl.hpp  |   7 --
 5 files changed, 50 insertions(+), 130 deletions(-)
```

### File: `storage/ndb/src/ndbapi/Ndb.cpp`

**Changed lines:**
```diff
-    // Serialize changes to m_ev_op with dropEventOperation
-    theImpl->lock();
-    theImpl->unlock();
```

### File: `storage/ndb/src/ndbapi/NdbDictionaryImpl.cpp`

**Changed lines:**
```diff
-NdbDictionaryImpl::executeSubscribeEvent(NdbEventOperationImpl & ev_op)
+NdbDictionaryImpl::executeSubscribeEvent(NdbEventOperationImpl & ev_op,
+                                         Uint32 & buckets)
-  return m_receiver.executeSubscribeEvent(m_ndb, ev_op);
+  return m_receiver.executeSubscribeEvent(m_ndb, ev_op, buckets);
-					NdbEventOperationImpl & ev_op)
+					NdbEventOperationImpl & ev_op,
+                                        Uint32 & buckets)
+  if (ret == 0)
+  {
+    buckets = m_data.m_sub_start_conf.m_buckets;
+  }
-  const Uint32 sigLen = signal->getLength();
-  /*
-   * If this is the last subscription stopped NdbEventBuffer needs
-   * to be notified.  NdbEventBuffer will clear eventbuffer and
-   * start ignoring Suma signals such as SUB_GCP_COMPLETE_REP.
-   */
-  m_impl->m_ndb.theEventBuffer->execSUB_STOP_CONF(subStopConf, sigLen);
-  const Uint32 sigLen = signal->getLength();
-  /*
-   * If this is the last subscription stopped NdbEventBuffer needs
-   * to be notified.  NdbEventBuffer will clear eventbuffer and
-   * start ignoring Suma signals such as SUB_GCP_COMPLETE_REP.
-   */
-  m_impl->m_ndb.theEventBuffer->execSUB_STOP_REF(subStopRef, sigLen);
-  const Uint32 sigLen = signal->getLength();
+  if (signal->getLength() == SubStartConf::SignalLength)
+  {
+    m_data.m_sub_start_conf.m_buckets = subStartConf->bucketCount;
+  }
+  else
+  {
+    /* 6.3 <-> 7.0 upgrade 
+     * 6.3 doesn't send required bucketCount.  
+     * ~0 indicates no bucketCount received
+     */
+    m_data.m_sub_start_conf.m_buckets = ~0;
+  }
-  /*
-   * If this is the first subscription NdbEventBuffer needs to be
-   * notified.  NdbEventBuffer will start listen to Suma signals
-   * such as SUB_GCP_COMPLETE_REP.  Also NdbEventBuffer will use
-   * the total bucket count from signal.
-   */
-  m_impl->m_ndb.theEventBuffer->execSUB_START_CONF(subStartConf, sigLen);
```

### File: `storage/ndb/src/ndbapi/NdbDictionaryImpl.hpp`

**Changed lines:**
```diff
-  int executeSubscribeEvent(class Ndb & ndb, NdbEventOperationImpl &);
+  int executeSubscribeEvent(class Ndb & ndb, NdbEventOperationImpl &, Uint32&);
+    struct SubStartConfData {
+      Uint32 m_buckets;
+    } m_sub_start_conf;
-  int executeSubscribeEvent(NdbEventOperationImpl &);
+  int executeSubscribeEvent(NdbEventOperationImpl &, Uint32 & buckets);
```

### File: `storage/ndb/src/ndbapi/NdbEventOperationImpl.cpp`

**Changed lines:**
```diff
-  if (m_ndb->theEventBuffer->m_prevent_nodegroup_change)
+  if (m_ndb->theEventBuffer->m_total_buckets == TOTAL_BUCKETS_INIT)
-    /*
-     * Since total count of sub data streams (Suma buckets)
-     * are initially set when the first subscription are setup,
-     * a dummy schema transaction are used to stop add or drop
-     * node to occur for first subscription.  Otherwise count may
-     * change before we are in a state to detect that correctly.
-     * This should not be needed since the handling of
-     * SUB_GCP_COMPLETE_REP in recevier thread(s) should handle
-     * this, but until sure this behaviour is kept.
-     */
+  m_ndb->theEventBuffer->add_op();
-  int r= NdbDictionaryImpl::getImpl(*myDict).executeSubscribeEvent(*this);
+  Uint32 buckets = 0;
+  int r= NdbDictionaryImpl::getImpl(*myDict).executeSubscribeEvent(*this,
+                                                                   buckets);
-    m_ndb->theEventBuffer->m_prevent_nodegroup_change = false;
+    /* Pre-7.0 kernel nodes do not return the number of buckets
+     * Assume it's == theNoOfDBnodes as was the case in 6.3
+     */
+    if (buckets == ~ (Uint32)0)
+      buckets = m_ndb->theImpl->theNoOfDBnodes;
+
+    m_ndb->theEventBuffer->set_total_buckets(buckets);
+  m_ndb->theEventBuffer->remove_op();
+  m_ndb->theEventBuffer->remove_op();
-  m_user_latest_GCI(0),
-  m_prevent_nodegroup_change(true),
-  /*
-   * When m_active_op_count is zero, SUB_GCP_COMPLETE_REP is
-   * ignored and no event data will reach application.
-   * Positive values will enable event data to reach application.
-   */
-  m_active_op_count++;
-}
-
-void
-NdbEventBuffer::remove_op()
-{
-  m_active_op_count--;
+  m_active_op_count++;
+}
+
+void
+NdbEventBuffer::remove_op()
+{
+  m_active_op_count--;
-  m_latest_complete_GCI = m_latestGCI = 0;
+  m_latest_complete_GCI = m_latestGCI = m_latest_poll_GCI = 0;
... (truncated)
```

### File: `storage/ndb/src/ndbapi/NdbEventOperationImpl.hpp`

**Changed lines:**
```diff
-  bool trylock() { return NdbMutex_Trylock(m_mutex) == 0; }
-  void execSUB_START_CONF(const SubStartConf * const, Uint32 len);
-  void execSUB_STOP_CONF(const SubStopConf * const, Uint32 len);
-  void execSUB_STOP_REF(const SubStopRef * const, Uint32 len);
-
-  Uint64 m_user_latest_GCI; // m_latestGCI copy for user thread
-  bool m_prevent_nodegroup_change;
```
