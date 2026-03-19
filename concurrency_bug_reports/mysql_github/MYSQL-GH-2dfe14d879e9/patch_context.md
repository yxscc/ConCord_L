# Patch Context: MYSQL-GH-2dfe14d879e9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2dfe14d879e92a7ceffed3baf2836cefc7533b44

### Commit Message
```
[PATCH] WL#8069: One more round of fixes to ensure that LCPs are
 started with all parts synchronized in one signal execution

---
 storage/ndb/include/kernel/signaldata/LCP.hpp |   1 +
 .../ndb/src/kernel/blocks/backup/Backup.cpp   | 220 ++++++------------
 .../ndb/src/kernel/blocks/backup/Backup.hpp   |   7 +-
 storage/ndb/src/kernel/blocks/dblqh/Dblqh.hpp |   6 +-
 .../ndb/src/kernel/blocks/dblqh/DblqhMain.cpp |  39 +---
 storage/ndb/src/kernel/blocks/dbtup/Dbtup.hpp |   9 +-
 .../ndb/src/kernel/blocks/dbtup/DbtupScan.cpp |  54 ++---
 7 files changed, 104 insertions(+), 232 deletions(-)
```

### File: `storage/ndb/include/kernel/signaldata/LCP.hpp`

**Changed lines:**
```diff
+  friend class Backup;
```

### File: `storage/ndb/src/kernel/blocks/backup/Backup.cpp`

**Changed lines:**
```diff
-  c_tup->release_lcp_scan(tabPtr.p->tableId, fragPtr.p->fragmentId);
+  c_tup->stop_lcp_scan(tabPtr.p->tableId, fragPtr.p->fragmentId);
+    ndbrequire(filePtr.i == ptr.p->prepareDataFilePtr);
-                            ptr,
-                            (filePtr.i == ptr.p->prepareDataFilePtr));
+                            ptr);
-  DEB_EXTRA_LCP(("(%u)Start lcp scan, round: %u",
-                 instance(),
-                 ptr.p->m_current_lcp_round));
+  DEB_EXTRA_LCP(("(%u)Start lcp scan",
+                 instance()));
-  if (ptr.p->m_current_lcp_round == 0)
-  {
-    jam();
-    c_tup->prepare_lcp_scan(tabPtr.p->tableId,
-                            fragPtr.p->fragmentId,
-                            ptr.p->m_lcp_max_page_cnt);
-  }
-  else
-  {
-    jam();
-    c_tup->restart_lcp_scan(tabPtr.p->tableId,
-                            fragPtr.p->fragmentId);
-    ndbrequire(filePtr.p->operation.newScan());
-  }
+  c_tup->start_lcp_scan(tabPtr.p->tableId,
+                        fragPtr.p->fragmentId,
+                        ptr.p->m_lcp_max_page_cnt);
-  Uint32 curr_lcp_round = ptr.p->m_current_lcp_round;
-                curr_lcp_round,
+                0,
-  Uint32 curr_lcp_round = ptr.p->m_current_lcp_round;
+  Uint32 curr_lcp_round = 0;
-  for (Uint32 i = 0; i < ptr.p->m_lcp_rounds; i++)
+    Uint32 i = curr_lcp_round;
-      if (i < curr_lcp_round)
+      if (!ptr.p->m_is_lcp_scan_active)
+        /**
+         * LCP scan is already completed.
+         */
-        return +1; /* Page scanned in previous LCP scan round */
+        return +1;
-      else if (i > curr_lcp_round)
+      if (page_id < ptr.p->m_lcp_current_page_scanned)
-        return -1; /* Page to be scanned in later LCP scan round */
+        return +1; /* Page have been scanned in this LCP scan round */
-      else /* i == curr_lcp_round */
+      else if (page_id > ptr.p->m_lcp_current_page_scanned)
-        if (!ptr.p->m_is_lcp_scan_active)
-        {
... (truncated)
```

### File: `storage/ndb/src/kernel/blocks/backup/Backup.hpp`

**Changed lines:**
```diff
-    Uint32 m_current_lcp_round;
+    Uint64 m_current_lcp_lsn;
-  void lcp_open_data_file(Signal*, BackupRecordPtr, bool);
-  void lcp_open_data_file_done(Signal*, BackupRecordPtr, bool);
+  void lcp_open_data_file(Signal*, BackupRecordPtr);
+  void lcp_open_data_file_done(Signal*, BackupRecordPtr);
+  void lcp_write_undo_log(Signal *signal, BackupRecordPtr);
```

### File: `storage/ndb/src/kernel/blocks/dblqh/Dblqh.hpp`

**Changed lines:**
```diff
-
-    Uint64 m_current_lcp_lsn;
-  Uint64 get_current_lcp_lsn(void);
-                          Uint32 & max_page_cnt,
-                          bool reset_flag);
+                          Uint32 & max_page_cnt);
```

### File: `storage/ndb/src/kernel/blocks/dblqh/DblqhMain.cpp`

**Changed lines:**
```diff
-Uint64
-Dblqh::get_current_lcp_lsn()
-{
-  lcpPtr.i = 0;
-  ptrCheckGuard(lcpPtr, clcpFileSize, lcpRecord);
-  return lcpPtr.p->m_current_lcp_lsn;
-}
-
-  fragptr.p->maxGciInLcp = fragptr.p->newestGci;
-  fragptr.p->maxGciCompletedInLcp = cnewestCompletedGci;
-    
-  {
-    LcpFragOrd *ord= (LcpFragOrd*)signal->getDataPtrSend();
-    *ord = lcpPtr.p->currentRunFragment.lcpFragOrd;
-    {
-      Logfile_client lgman(this, c_lgman, 0);
-      lcpPtr.p->m_current_lcp_lsn = lgman.exec_lcp_frag_ord(signal,
-                                                            m_curr_local_lcp_id);
-      DEB_LCP(("(%u)Start LCP of tab(%u,%u),current_lcp_lsn: %llu",
-              instance(),
-              fragptr.p->tabRef,
-              fragptr.p->fragId,
-              lcpPtr.p->m_current_lcp_lsn));
-    }
-    jamEntry();
-  }
-                          Uint32 & max_page_cnt,
-                          bool reset_flag)
+                          Uint32 & max_page_cnt)
+  /**
+   * Now the LCP is actually starting, we set the maxGciInLcp and
+   * maxGciCompletedInLcp at this point and we get the row count
+   * change row counts to calculate various values for the LCP.
+   */
+  fragptr.p->maxGciInLcp = fragptr.p->newestGci;
+  fragptr.p->maxGciCompletedInLcp = cnewestCompletedGci;
-                            reset_flag);
+                            true);
-      lcpPtr.p->m_current_lcp_lsn = 0;
```

### File: `storage/ndb/src/kernel/blocks/dbtup/Dbtup.hpp`

**Changed lines:**
```diff
-  void prepare_lcp_scan(Uint32 tableId,
-                        Uint32 fragmentId,
-                        Uint32 & max_page_cnt);
-  void restart_lcp_scan(Uint32 tableId, Uint32 fragmentId);
-  void release_lcp_scan(Uint32 tableId, Uint32 fragmentId);
+  void start_lcp_scan(Uint32 tableId,
+                      Uint32 fragmentId,
+                      Uint32 & max_page_cnt);
+  void stop_lcp_scan(Uint32 tableId, Uint32 fragmentId);
```

### File: `storage/ndb/src/kernel/blocks/dbtup/DbtupScan.cpp`

**Changed lines:**
```diff
-    else
+    else if (AccScanReq::getLcpScanFlag(req->requestInfo))
-      scanPtr.p->m_endPage = RNIL;
+      ndbrequire((bits & ScanOp::SCAN_DD) == 0);
+      ndbrequire((bits & ScanOp::SCAN_LOCK) == 0);
-
-    if (AccScanReq::getLcpScanFlag(req->requestInfo))
+    else
-      ndbrequire((bits & ScanOp::SCAN_DD) == 0);
-      ndbrequire((bits & ScanOp::SCAN_LOCK) == 0);
+      scanPtr.p->m_endPage = RNIL;
+                g_eventLogger->info("scan.m_endPage = %u, frag_max_page_cnt = %u, page_no: %u",
+                  scan.m_endPage,
+                  frag.m_max_page_cnt,
+                  key.m_page_no);
-Dbtup::restart_lcp_scan(Uint32 tableId, Uint32 fragId)
-{
-  jamEntry();
-  TablerecPtr tablePtr;
-  tablePtr.i = tableId;
-  ptrCheckGuard(tablePtr, cnoOfTablerec, tablerec);
-
-  FragrecordPtr fragPtr;
-  fragPtr.i = RNIL;
-  getFragmentrec(fragPtr, fragId, tablePtr.p);
-  ndbrequire(fragPtr.i != RNIL);
-  Fragrecord& frag = *fragPtr.p;
-
-  ndbrequire(frag.m_lcp_scan_op != RNIL && c_lcp_scan_op != RNIL);
-  ScanOpPtr scanPtr;
-  c_scanOpPool.getPtr(scanPtr, frag.m_lcp_scan_op);
-
-  ndbrequire(scanPtr.p->m_fragPtrI == fragPtr.i);
-
-  new (scanPtr.p) ScanOp;
-  scanPtr.p->m_fragPtrI = fragPtr.i;
-  scanPtr.p->m_state = ScanOp::First;
-  scanPtr.p->m_last_seen = __LINE__;
-
-  ndbassert(frag.m_lcp_keep_list_head.isNull());
-  ndbassert(frag.m_lcp_keep_list_tail.isNull());
-}
-
-void
-Dbtup::release_lcp_scan(Uint32 tableId, Uint32 fragId)
+Dbtup::stop_lcp_scan(Uint32 tableId, Uint32 fragId)
-Dbtup::prepare_lcp_scan(Uint32 tableId,
-                        Uint32 fragId,
-                        Uint32 & max_page_cnt)
+Dbtup::start_lcp_scan(Uint32 tableId,
... (truncated)
```
