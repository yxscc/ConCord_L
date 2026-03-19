# Patch Context: MYSQL-GH-46558ef21489

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/46558ef21489ff7209d21abe787ca64370053dce

### Commit Message
```
[PATCH] Bug#20648778 - NDB SUMA SUSPICIOUS HANDLING OF OUT-OF-BUFFER
 IN SUMA CODE

The purpose of buffering data changes in Suma is to ensure subscribers
receiving an intact supply of data changes despite a data node
failure. This is achieved by peer nodes from the failed node's group
resending the unacknowledged data changes from the event buffer store,
as well as forwarding newer data changes.

Lack of event buffer space in one bucket when buffering data changes
or GCP complete report starts an out-of-buffer-release (OOBR) process
which ends when all buckets' buffered changes are released.

An out of buffer handling releases the bucket buffers first
before resuming buffering.  Any peer node failure during an OOBR will
affect the resendability due to the data changes needed for resending
are not available in the buffers anymore.

In the current code, the start and end of OOBR process are marked by
setting 2 different non-zero values to the variable
'm_out_of_buffer_gci' : 'm_last_complete_gci - 1' and
Max(m_max_seen_gci, m_last_complete_gci) respectively. If
'm_out_of_buffer_gci' is set, it will be reset back to 0 at the next
epoch boundary.

When set, it prohibits the following buffer access :
a) seizing new pages
b) new out_of_buffer handling
c) starting resending (due to potential holes in the data streams
introduced by released pages)

Problem : If OOBR takes longer time, resetting will be done
prematurely, i.e., before all buffers are released, and thus OOBR
messes up with concurrent a), b) or c) mentioned above.

Solution: Ensure that resuming event buffering takes place only
after OOBR process finishes for all buckets.

In addition to mark the end point of OOBR correctly, this patch also
includes the following:
- Introducing a state machine and defining the states (NORMAL, CLEARING,
  PARTIAL) and transitions
  -- CLEARING : OOBR is going on and resendability is not possible
  -- PARTIAL : OOBR is finished, buffering is resumed, but resendability
     is no
```

### File: `storage/ndb/src/kernel/blocks/ERROR_codes.txt`

**Changed lines:**
```diff
-Next SUMA 13060
+Next SUMA 13063
+13052: Ignore execSUB_GCP_COMPLETE_ACK from subscribers to fill Suma buffers
+       and provoke SUMA out_of_buffer at start_resend (though it is slightly
+       non-standard as the SUB_GCP_COMPLETE_ACKs are 'lost')
+13060: Ignore execSUB_GCP_COMPLETE_ACK from subscribers and provoke
+       SUMA out_of_buffer during resend_bucket
+13061: Delay resending and provoke SUMA out_of_buffer after takeover
+       but before resending is completed
+13062: Part of 13061. Crash a node before SUB_GCP_COMPLETE_REP is sent to
+       event API, s.t.,  peer node starts resending.
+       Also 13061 and 13062 shows that event-API flushes all
+       incomplete buckets having epochs <= MISSING_DATA-epoch,
+       including the non-sent-epoch at node crash.
```

### File: `storage/ndb/src/kernel/blocks/suma/Suma.cpp`

**Changed lines:**
```diff
-  m_out_of_buffer_gci = 0;
+  m_fully_buffering_after_gci = 0;
+  m_max_fully_acked_gci = UINT64_MAX;
+    Bucket_mask resend_buckets;
-          start_resend(signal, i);
+          // Calculate m_max_fully_acked_gci for start_resend
+          resend_buckets.set(i);
+          if (c_buckets[i].m_max_acked_gci < m_max_fully_acked_gci) {
+            m_max_fully_acked_gci = c_buckets[i].m_max_acked_gci;
+          }
+        // Calculate m_max_fully_acked_gci for start_resend
+        resend_buckets.set(i);
+        if (c_buckets[i].m_max_acked_gci < m_max_fully_acked_gci) {
+          m_max_fully_acked_gci = c_buckets[i].m_max_acked_gci;
+        }
+      }
+    }
+    // Start resend
+    for (Uint32 i = 0; i < c_no_of_buckets; i++) {
+      if (resend_buckets.get(i)) {
+        if (ERROR_INSERTED(13052)) {
+          jam();
+          g_eventLogger->info(
+              "Suma::execNODE_FAILREP cleared error "
+              "insertion 13052 simulating OOB");
+          CLEAR_ERROR_INSERT_VALUE;
+          out_of_buffer(signal);
+        }
+
-    Page_pos save_pos = c_buckets[bucket].m_buffer_head;
-    if (likely((dst1 = get_buffer_ptr(signal, bucket, gci, sz1, 1)) &&
-               (dst2 = get_buffer_ptr(signal, bucket, gci, sz2, 2)))) {
+
+    if (unlikely(buffering_disabled())) {
-      dst1[0] = subPtr.i;
-      dst1[1] = schemaVersion;
-      dst1[2] = (event << 16) | lsptr[0].sz;
-      dst1[3] = any_value;
-      dst1[4] = transId1;
-      dst1[5] = transId2;
-      dst1 += buffer_header_sz;
-      memcpy(dst1, lsptr[0].p, lsptr[0].sz << 2);
-      dst1 += lsptr[0].sz;
-      memcpy(dst1, lsptr[2].p, lsptr[2].sz << 2);
-      ndbrequire(f_trigBufferSize == lsptr[0].sz + lsptr[2].sz);
-      memcpy(dst2, lsptr[1].p, lsptr[1].sz << 2);
-      ndbrequire(b_trigBufferSize == lsptr[1].sz);
-    } else if (dst1 != nullptr) {
+      DBUG_VOID_RETURN;
+    }
... (truncated)
```

### File: `storage/ndb/src/kernel/blocks/suma/Suma.hpp`

**Changed lines:**
```diff
+
+  /**
+   * Event buffers hold the stream of data changes of unack'd epochs,
+   * which will be resent to subscribers when a peer node
+   * fails. However, during an out-of-buffer (OOB) situation, data
+   * changes could not be buffered and thus creating a gap in the
+   * event stream. This jeopardizes the resendability.
+   *
+   * An OOB is handled by stopping all buffer accessess while they are
+   * being cleared in order to make the space available again.
+   * When buffering is resumed, the ongoing epochs may be bufferred
+   * partially and then new ones will be buffered fully.
+   *
+   * From the time out_of_buffer handling is started until
+   * all unacknowledged epochs are completely buffered,
+   * resending will not be possible.
+   *
+   * Resendability becomes NORMAL when the first fully-buffered
+   * epoch is acked by all the subscribers.
+   *
+   * The flow is described by the following state machine :
+   * States:
+   * NORMAL : Buffering as normal, all unacked epochs are resendable
+   * CLEARING : Not buffering, nothing resendable
+   * PARTIAL : Buffering as normal, nothing resendable
+   *
+   * The states are represented by the variable m_fully_buffering_after_gci :
+   * m_fully_buffering_after_gci == 0   : NORMAL state
+   * m_fully_buffering_after_gci == MAX_UINT64 : CLEARING state
+   * 0 < m_fully_buffering_after_gci < MAX_UINT64 : PARTIAL state
+   *   where the epoch next to m_fully_buffering_after_gci will be the
+   *   first whole epoch buffered
+   */
+
+  /**
+   * Representing the combined states of buffering and resendability.
+   */
+  Uint64 m_fully_buffering_after_gci;
+
+  // Minimum of all buckets' m_max_acked_gci
+  Uint64 m_max_fully_acked_gci;
+
+  // Relevant transitions :
+
+  // NORMAL -> CLEAR : m_fully_buffering_after_gci = UINT_MAX64
+  void disable_buffering();
+  bool buffering_disabled()
+      const;  // (m_fully_buffering_after_gci == UINT_MAX64)
+  // PARTIAL -> NORMAL
+  void enable_normal_resending();
... (truncated)
```

### File: `storage/ndb/src/ndbapi/NdbEventOperationImpl.cpp`

**Changed lines:**
```diff
+
+    // g_eventLogger->info("Flushing %u/%u", Uint32(array[minpos] >> 32),
+    // Uint32(array[minpos]));
+
+      /*
+      g_eventLogger->info("Ndb 0x%x %s : m_latestGCI %u/%u",
+                          m_ndb->getReference(), m_ndb->getNdbObjectName(),
+                          Uint32(gci >> 32), Uint32(gci));
+      */
-      if (unlikely(m_startup_hack)) {
+      if (unlikely(m_startup_hack) ||
+          bucket->m_state == Gci_container::GC_INCONSISTENT) {
+        if (bucket->m_state == Gci_container::GC_INCONSISTENT) {
+          g_eventLogger->info("Ndb 0x%x %s : Inconsistent epoch %u/%u",
+                              m_ndb->getReference(), m_ndb->getNdbObjectName(),
+                              Uint32(gci >> 32), Uint32(gci));
+          // Received inconsistent epoch. Release all incomplete epochs
+          // received before it.
+        }
```

### File: `storage/ndb/test/ndbapi/test_event.cpp`

**Changed lines:**
```diff
+#include <NdbMgmd.hpp>
+/**
+ * Reads a config variable id and value from the test context
+ * change the config and restarts the data nodes.
+ */
+
+int runChangeDataNodeConfig(NDBT_Context *ctx, NDBT_Step *step) {
+  int num_config_vars = ctx->getProperty("NumConfigVars", Uint32(0));
+
+  g_info << "#conf vars " << num_config_vars << endl;
+
+  for (int c = 1; c <= num_config_vars; c++) {
+    BaseString varId;
+    BaseString varVal;
+    varId.assfmt("ConfigVarId%u", c);
+    varVal.assfmt("ConfigValue%u", c);
+
+    int config_var_id = ctx->getProperty(varId.c_str(), (Uint32)NULL);
+
+    Uint32 new_config_value = ctx->getProperty(varVal.c_str(), (Uint32)0);
+
+    g_err << "Setting config var_id " << config_var_id
+          << " with new_config_val " << new_config_value << endl;
+
+    // Override the config
+    NdbMgmd mgmd;
+
+    Uint32 old_config_value = 0;
+    CHK(mgmd.change_config32(new_config_value, &old_config_value,
+                             CFG_SECTION_NODE, config_var_id),
+        "Change config failed");
+
+    g_err << "Changing config succeded, old value : " << old_config_value
+          << " new value " << new_config_value << endl;
+
+    // Save the old_value in the test property 'config_var%u'.
+    ctx->setProperty(varVal.c_str(), old_config_value);
+  }
+
+  g_err << "Restarting nodes with new config." << endl;
+
+  // Restart cluster to get the new config value
+  NdbRestarter restarter;
+  CHK(restarter.restartAll() == 0, "Restart all failed");
+
+  CHK(restarter.waitClusterStarted() == 0, "Cluster has not started");
+  CHK_NDB_READY(GETNDB(step));
+  g_err << "Nodes restarted with new config." << endl;
+  return NDBT_OK;
+}
... (truncated)
```

### File: `storage/ndb/test/run-test/daily-devel--07-tests.txt`

**Changed lines:**
```diff
+
+cmd: test_event
+args: -n SumaOutOfBuffer T3
+max-time: 480
```
