# Patch Context: MYSQL-GH-1c92a4b53fef

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/1c92a4b53fefbc4d381ae0b03d707f2a344e8f2c

### Commit Message
```
[PATCH] Bug#29832974 Refactor: Make synchronize_threads_for_blocks()
 ignore proxy blocks.
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

synchronize_threads_for_blocks() explicitly ignored the current threads,
this patch changes this to excluding proxy block instances instead.

Only current use of synchronize_threads_for_blocks() is in DBDIH and
indirectly from QMGR, both from main thread, there it synchronize with all
DBTC worker block threads, the proxy DBTC block was excluded since it
happen to be in main thread.

That is, no functional change with current code.

Rather this change will be utilized in later patch with bug fix.

Also a minor bug fix is that wrong variable instance instead of (block)
index was used as first index to thr_map when calculating the array size.

Reviewed-by: Mikael Ronström <mikael.ronstrom@oracle.com>
---
 .../ndb/src/kernel/blocks/dbdih/DbdihMain.cpp |  8 +++++++
 storage/ndb/src/kernel/vm/SimulatedBlock.cpp  |  5 ++--
 storage/ndb/src/kernel/vm/mt.cpp              | 24 ++++++++++++-------
 storage/ndb/src/kernel/vm/mt.hpp              |  7 +++---
 4 files changed, 30 insertions(+), 14 deletions(-)
```

### File: `storage/ndb/src/kernel/blocks/dbdih/DbdihMain.cpp`

**Changed lines:**
```diff
+    /* Wait until all DIVERIFYCONF sent (from DBDIH) to any DBTC worker have
+     * been received.
+     * This function is also called from Dbdih::execUNBLOCK_COMMIT_ORD() which
+     * can be called from QMGR by EXECUTE_DIRECT (they must share thread to
+     * share the relevant state without explicit synchronization).
+     * The below synchronization depends on that signals from QMGR to any DBTC
+     * worker ends up in same signal queue as signals from DBDIH.
+     */
```

### File: `storage/ndb/src/kernel/vm/SimulatedBlock.cpp`

**Changed lines:**
```diff
-  Uint32 cnt = mt_get_thread_references_for_blocks(blocks, getThreadId(),
-                                                   ref, NDB_ARRAY_SIZE(ref));
+  Uint32 cnt = mt_get_thread_references_for_blocks_no_proxy(blocks,
+                                                            ref,
+                                                            NDB_ARRAY_SIZE(ref));
```

### File: `storage/ndb/src/kernel/vm/mt.cpp`

**Changed lines:**
```diff
+static Uint32 block_instance_count[NO_OF_BLOCKS];
+    {
-
+    }
+    block_instance_count[b] = cnt;
-mt_get_thread_references_for_blocks(const Uint32 blocks[], Uint32 threadId,
-                                    Uint32 dst[], Uint32 len)
+mt_get_thread_references_for_blocks_no_proxy(const Uint32 blocks[],
+                                             Uint32 dst[], Uint32 len)
-  mask.set(threadId);
-    Uint32 index = block - MIN_BLOCK_NO;
-    for (Uint32 instance = 0; instance < NDB_ARRAY_SIZE(thr_map[instance]); instance++)
+    const Uint32 index = block - MIN_BLOCK_NO;
+    const Uint32 instance_count = block_instance_count[index];
+    require(instance_count <= NDB_ARRAY_SIZE(thr_map[index]));
+    // If more than one instance, avoid proxy instance 0
+    const Uint32 first_instance = (instance_count > 1) ? 1 : 0;
+    for (Uint32 instance = first_instance;
+         instance < instance_count;
+         instance++)
-      if (thr_no == thr_map_entry::NULL_THR_NO)
-        break;
+      require(thr_no != thr_map_entry::NULL_THR_NO);
+  require(mask.count() == cnt);
```

### File: `storage/ndb/src/kernel/vm/mt.hpp`

**Changed lines:**
```diff
- *   (excluding ownThreadId
+ *   (excluding proxy block instances)
-Uint32 mt_get_thread_references_for_blocks(const Uint32 blocks[],
-                                           Uint32 ownThreadId,
-                                           Uint32 dst[], Uint32 len);
+Uint32 mt_get_thread_references_for_blocks_no_proxy(const Uint32 blocks[],
+                                                    Uint32 dst[], Uint32 len);
```
