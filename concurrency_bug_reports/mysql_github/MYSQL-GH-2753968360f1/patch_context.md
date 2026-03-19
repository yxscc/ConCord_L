# Patch Context: MYSQL-GH-2753968360f1

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2753968360f1f0749294f205fd593a7c048def61

### Commit Message
```
[PATCH] Bug#35660890 Scans of multi ranges can lose fragment locks
 for second and onwards ranges

Part 1/3
Add mechanism to check that fragment locks are released by
LQH/QLQH block executing threads after each signal execution
from the job buffer.

This gives a safety net around making changes to fragment
locking, checking that fragment lock tenure is always contained
within a single signal execution's scope.

The checks are added to the existing 'debug' global variable
initialisation, so not active in production.

Change-Id: If50e89ad35fb8a57f1500c085054b2199bcb1eb6

Bug#35660890 Scans of multi ranges can lose fragment locks for second and onwards ranges

Part 2/3

Add testcase showing the reported problem.

Reproducing the problem as-is requires concurrency between MRR
scans using query threads and update operations committing on
the LDM thread.

However the root cause of the failure is a lack of lock coverage
during the MRR scan.

Adding a self-check to the scan code that the required lock is
held causes the problem to surface simply by executing an
MRR scan on a query thread.

This patch :
 - Adds a 'thread holds scan lock' assertion to the LQH code
   which iterates multiple scan rows per RTB
   - Could be other useful places to add such an assertion
 - Adds a testcase running a number of MRR scans on a
   cluster with query threads

Change-Id: Ic6b725db6e70dcec7ce2b110084c2d63ad6be71b

Bug#35660890 Scans of multi ranges can lose fragment locks for second and onwards ranges

Part 3/3

Fix as proposed in bug report, remove lock release from
accScanCloseConfLab()

This avoids releasing the fragment lock early in the MRR
scan.

If this release is required for another execution sequence
then it is likely to trigger the check added in patch 1/3
if that sequence is covered by testing.

Change-Id: I6a7c7c8218e20c82254c399e02d426faf6dd9858
---
 .../suite/ndb/r/ndb_query_thread_mrr.result   |  9 ++++
 .../suite/ndb/t/ndb_query_thread_mrr.cnf      |  4 ++
 .../suite/ndb
```

### File: `mysql-test/suite/ndb/r/ndb_query_thread_mrr.result`

**Changed lines:**
```diff
+create table t1 (a int primary key,
+b int,
+c int,
+key(c)) engine = ndb;
+Insert a number of rows
+Define a statement that will use MRR to read
+Run a number of iterations to likely get query thread usage
+Cleanup
+drop table t1;
```

### File: `mysql-test/suite/ndb/t/ndb_query_thread_mrr.cnf`

**Changed lines:**
```diff
+!include ../my.cnf
+[cluster_config.1]
+AutomaticThreadConfig=1
+NumCPUs=4
```

### File: `mysql-test/suite/ndb/t/ndb_query_thread_mrr.test`

**Changed lines:**
```diff
+source include/have_ndb.inc;
+
+create table t1 (a int primary key,
+                 b int,
+                 c int,
+                 key(c)) engine = ndb;
+
+--echo Insert a number of rows
+let $rows=100;
+let $i=$rows;
+
+--disable_query_log
+--disable_result_log
+while($i)
+{
+  --eval insert into t1 values ($i, $i, $i);
+  --dec $i
+}
+--enable_result_log
+--enable_query_log
+
+--echo Define a statement that will use MRR to read
+
+let $q=  select * from t1 where
+    (c > 1 and c < 6) or        
+    (c > 20 and c < 30) or
+    (c > 60 and c < 65) or
+    (c > 70 and c < 73) or
+    (c > 200 and c < 210) order by a;
+
+#--echo Show use of MRR
+#--eval explain format=json into @e $q
+#select json_extract(@e, "$.query_block.ordering_operation.table.using_MRR") as using_MRR;
+
+
+--echo Run a number of iterations to likely get query thread usage
+
+--disable_query_log
+--disable_result_log
+let $iter=50;
+while ($iter)
+{
+  --eval $q
+  --dec $iter
+}
+--enable_result_log
+--enable_query_log
+
+--echo Cleanup
+
... (truncated)
```

### File: `storage/ndb/src/kernel/blocks/dblqh/Dblqh.hpp`

**Changed lines:**
```diff
+  /* Frag lock checks */
+  bool have_frag_scan_access() const;
+  /*
+    bool have_frag_read_key_access() const;
+    bool have_frag_write_key_access() const;
+    bool have_frag_exclusve_access() const;
+  */
+
+#if defined(USE_INIT_GLOBAL_VARIABLES)
+  void checkInitGlobalVariables() override;
+#endif
+inline bool Dblqh::have_frag_scan_access() const {
+  if (qt_likely(globalData.ndbMtQueryThreads > 0))
+    return (m_fragment_lock_status == FRAGMENT_LOCKED_IN_SCAN_MODE);
+
+  return true;
+}
+
```

### File: `storage/ndb/src/kernel/blocks/dblqh/DblqhInit.cpp`

**Changed lines:**
```diff
+  init_global_block();
```

### File: `storage/ndb/src/kernel/blocks/dblqh/DblqhMain.cpp`

**Changed lines:**
```diff
-    release_frag_access(prim_tab_fragptr.p);
+    /* Request to call again */
+    ndbrequire(have_frag_scan_access());
+
+#if defined(USE_INIT_GLOBAL_VARIABLES)
+void Dblqh::checkInitGlobalVariables() {
+  /* Called between signal executions in the job buffer */
+  if (qt_likely(globalData.ndbMtQueryThreads > 0)) {
+    if (unlikely(m_fragment_lock_status != FRAGMENT_UNLOCKED)) {
+      jam();
+      jamLine(refToMain(reference()));
+      jamLine(refToInstance(reference()));
+      jamLine(m_fragment_lock_status);
+      jamLine(m_old_fragment_lock_status);
+
+      g_eventLogger->error(
+          "Block %u instance %u should be unlocked but has "
+          "fragment lock status %u "
+          "old status %u",
+          refToMain(reference()), refToInstance(reference()),
+          m_fragment_lock_status, m_old_fragment_lock_status);
+
+      const bool fragmentLockReleased = false;
+      ndbrequire(fragmentLockReleased);
+    }
+  }
+}
+#endif
```

### File: `storage/ndb/src/kernel/vm/SimulatedBlock.cpp`

**Changed lines:**
```diff
+
+void SimulatedBlock::init_global_block() {
+#ifdef NDBD_MULTITHREADED
+  mt_init_global_variables_block(m_threadId, this);
+#endif
+}
+#if defined(USE_INIT_GLOBAL_VARIABLES)
+void SimulatedBlock::checkInitGlobalVariables() {
+  jam();
+  jamLine(refToMain(reference()));
+  jamLine(refToInstance(reference()));
+
+  /* Blocks must override */
+  g_eventLogger->error(
+      "Unimplemented checkInitGlobalVariables in block %u instance %u\n",
+      refToMain(reference()), refToInstance(reference()));
+  ndbabort();
+}
+#endif
+
```

### File: `storage/ndb/src/kernel/vm/SimulatedBlock.hpp`

**Changed lines:**
```diff
+  void init_global_block();
+#if defined(USE_INIT_GLOBAL_VARIABLES)
+  /**
+   * Optional method to check / init global variables between
+   * job buffer signal executions
+   */
+  virtual void checkInitGlobalVariables();
+#endif
+
```

### File: `storage/ndb/src/kernel/vm/mt.cpp`

**Changed lines:**
```diff
+  Uint32 m_global_variables_block_instances;
+  SimulatedBlock *m_global_variables_block[MAX_INSTANCES_PER_THREAD];
+    for (Uint32 i = 0; i < selfptr->m_global_variables_block_instances; i++)
+      selfptr->m_global_variables_block[i]->checkInitGlobalVariables();
+
+void mt_init_global_variables_block(Uint32 self, SimulatedBlock *block) {
+  struct thr_repository *rep = g_thr_repository;
+  struct thr_data *selfptr = &rep->m_thread[self];
+  const Uint32 inx = selfptr->m_global_variables_block_instances;
+  selfptr->m_global_variables_block[inx] = block;
+  selfptr->m_global_variables_block_instances = inx + 1;
+}
+
```

### File: `storage/ndb/src/kernel/vm/mt.hpp`

**Changed lines:**
```diff
+void mt_init_global_variables_block(Uint32, class SimulatedBlock *);
```
