# Patch Context: MYSQL-GH-c2b3074f23f9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c2b3074f23f9fa6f06c084f0cae42d358192529f

### Commit Message
```
[PATCH] Bug#36113505 Revive NdbMutex_DeadlockDetector

Patch is a fix of the deadlock *prediction* implemented by comparing the
lock order we have previously seen among the mutex and collected in the
before/after set of mutexes.

Existing implementation detected lots of false positives as it did not
take the different combinations of the locks seen into consideration.
- It just flagged a deadlock if we now try to take a lock which has
previously been taken 'before' any of the other lock we already hold.

That turned out to be a too course 'filter' to decide deadlocking combinations.
Thus this patch introduce collection of all the different lock combinations
held 'before' each lock and check these when a new lock is to be taken.

We also needed to rule out lock combinations where a common set of lock
where held 'before', both by the current thread and the other locks
combination seen before, e.g, if

  before locks ---- thread now hold  --- try to take
  [x, A, B]           [x, B]               [ A ]

The reverse lock order of A,B, vs now trying to lock B,A could have
been a classic deadlock. However as the before-combination also held
the x-lock, which this thread also hold, it prevent the A/B locks
from being taken at the same time -> no deadlocks

Patch also add excemption logic for 'non-blocking' locks, that is:
  - Try-locks
  - 'Locks' not implemented as a mutex, but use some 'state' info
    to guard against multiple thread entering  the same code region/state

The later is supported by the new functions NdbMutex_EnterSerializedRegion()
and NdbMutex_LeaveSerializedRegion() which enter the 'lock' information into
the deadlock detector internal structures.

Patch also has some refactoring of the DD-data structures
1) Moved struct decl from header file into cpp-file
2) Utilty functions made struct member methods.
3) Removed 'extern C' declaration, it is now all C++
4) Changed some arguments from taking a NdbMutex* to a mutex_state* instead
5) Renamed variables fr
```

### File: `storage/ndb/include/portlib/NdbMutex.h`

**Changed lines:**
```diff
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+/**
+ * In some cases the program logic guarantee serialized access to
+ * code region where we may lock mutexes in different order.
+ * In such cases the serialized access protects against deadlocks
+ * which we else would have encountered.
+ * As there are no NdbMutex::m_mutex_state's representing this
+ * lock protection in the DEADLOCK_DETECTOR(DD), it may predict
+ * false positives in such cases.
+ *
+ * The 'SerializedRegion' functions provide a way to represent
+ * these non-NdbMutex locks into the DEADLOCK_DETECTOR.
+ */
+ndb_mutex_state *NdbMutex_CreateSerializedRegion(void);
+void NdbMutex_DestroySerializedRegion(struct ndb_mutex_state *);
+void NdbMutex_EnterSerializedRegion(struct ndb_mutex_state *);
+void NdbMutex_LeaveSerializedRegion(struct ndb_mutex_state *);
+#endif
+
```

### File: `storage/ndb/src/common/portlib/NdbMutex.cpp`

**Changed lines:**
```diff
-    ndb_mutex_created(pNdbMutex);
+    ndb_mutex_created(pNdbMutex->m_mutex_state);
-  ndb_mutex_destoyed(p_mutex);
+  ndb_mutex_destroyed(p_mutex->m_mutex_state);
-  ndb_mutex_locked(p_mutex);
+  ndb_mutex_locked(p_mutex->m_mutex_state);
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  ndb_mutex_unlocked(p_mutex->m_mutex_state);
+#endif
+
-#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
-  ndb_mutex_unlocked(p_mutex);
-#endif
-
-  if (result == 0) {
-    ndb_mutex_try_locked(p_mutex);
+  if (result == 0) {  // trylock got the lock
+    ndb_mutex_locked(p_mutex->m_mutex_state, /*is_blocking=*/false);
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+ndb_mutex_state *NdbMutex_CreateSerializedRegion(void) {
+  ndb_mutex_state *mutex_state = nullptr;
+  ndb_mutex_created(mutex_state);
+  return mutex_state;
+}
+
+void NdbMutex_DestroySerializedRegion(struct ndb_mutex_state *mutex_state) {
+  ndb_mutex_destroyed(mutex_state);
+}
+
+void NdbMutex_EnterSerializedRegion(struct ndb_mutex_state *mutex_state) {
+  /* Note: Exclude the region 'lock' from deadlock detection */
+  ndb_mutex_locked(mutex_state, /*is_blocking=*/false);
+}
+
+void NdbMutex_LeaveSerializedRegion(struct ndb_mutex_state *mutex_state) {
+  ndb_mutex_unlocked(mutex_state);
+}
+#endif
```

### File: `storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.cpp`

**Changed lines:**
```diff
-#include <NdbThread.h>
+#include <Bitmask.hpp>
+#include <vector>
+
+#include "my_stacktrace.h"
+
+/**
+ * ndb_mutex_state and ndb_mutex_thr_state represents the lock-graph
+ * of locks being held and waited for by each thread.
+ */
+
+class nmdd_mask {
+ public:
+  nmdd_mask() : m_data() {}
+
+  unsigned size() const {  // Size in number of bits
+    return m_data.size() * 32;
+  }
+  void set(unsigned no);
+  void clear(unsigned no);
+  bool check(unsigned no) const;
+  bool equal(const nmdd_mask *mask) const;
+  bool overlaps(const nmdd_mask *mask) const;
+  unsigned first_zero_bit() const;
+
+ private:
+  std::vector<Uint32> m_data;
+};
+
+typedef std::vector<ndb_mutex_state *> nmdd_mutex_array;
+typedef std::vector<nmdd_mask> nmdd_mutex_combinations;
+
+/**
+ * mutex_set represent a set of locks being being held.
+ * The locks being held is registered both by its mutex-no in 'mask',
+ * as well with its 'mutex_state' in a list.
+ * - The mask provide a quick way of checking if lock(s) are held.
+ * - The list makes it possible to traverse the full set of locks
+ *   being in effect.
+ */
+struct nmdd_mutex_set {
+  nmdd_mutex_array m_list;
+  nmdd_mask m_mask;
+
+  void add(ndb_mutex_state *);
+  void remove(ndb_mutex_state *);
+};
+
+struct ndb_mutex_state {
+  const unsigned m_no; /* my mutex "id" (for access in masks) */
... (truncated)
```

### File: `storage/ndb/src/common/portlib/NdbMutex_DeadlockDetector.h`

**Changed lines:**
```diff
-#include <NdbMutex.h>
-
-struct nmdd_mask {
-  unsigned char *m_mask;
-  unsigned m_len;
-};
-
-struct nmdd_mutex_array {
-  NdbMutex **m_array;
-  unsigned m_used;
-  unsigned m_array_len;
-};
-
-struct ndb_mutex_state {
-  struct nmdd_mask
-      m_locked_before_mask; /* mutexes held when locking this mutex */
-  struct nmdd_mutex_array
-      m_locked_before_list; /* mutexes held when locking this mutex */
-
-  struct nmdd_mutex_array
-      m_locked_after_list; /* mutexes locked when holding this mutex*/
-  struct nmdd_mask m_locked_after_mask; /* mask (for quick check) */
-
-  unsigned m_no; /* my mutex "id" (for access in masks) */
-};
-
-struct ndb_mutex_thr_state {
-  struct nmdd_mutex_array m_mutexes_locked;
-};
-
-#ifdef __cplusplus
-extern "C" {
-#endif
-
-void ndb_mutex_created(NdbMutex *);
-void ndb_mutex_destoyed(NdbMutex *);
-void ndb_mutex_locked(NdbMutex *);
-void ndb_mutex_unlocked(NdbMutex *);
-void ndb_mutex_try_locked(NdbMutex *);
+void ndb_mutex_created(struct ndb_mutex_state *&);
+void ndb_mutex_destroyed(struct ndb_mutex_state *&);
+void ndb_mutex_locked(struct ndb_mutex_state *, bool is_blocking = true);
+void ndb_mutex_unlocked(struct ndb_mutex_state *);
-void ndb_mutex_thread_init(struct ndb_mutex_thr_state *);
-void ndb_mutex_thread_exit();
-
-#ifdef __cplusplus
-}
-#endif
+void ndb_mutex_thread_init(struct ndb_mutex_thr_state *&);
... (truncated)
```

### File: `storage/ndb/src/common/portlib/NdbThread.cpp`

**Changed lines:**
```diff
-  struct ndb_mutex_thr_state m_mutex_thr_state;
+  struct ndb_mutex_thr_state *m_mutex_thr_state;
-      ndb_mutex_thread_init(&ss->m_mutex_thr_state);
+      ndb_mutex_thread_init(ss->m_mutex_thr_state);
-  ndb_mutex_thread_init(&tmpThread->m_mutex_thr_state);
+  ndb_mutex_thread_init(tmpThread->m_mutex_thr_state);
-  ndb_mutex_thread_init(&tmpThread->m_mutex_thr_state);
+  ndb_mutex_thread_init(tmpThread->m_mutex_thr_state);
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+    ndb_mutex_thread_exit((*p_thread)->m_mutex_thr_state);
+#endif
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+    ndb_mutex_thread_exit(g_main_thread->m_mutex_thr_state);
+#endif
```

### File: `storage/ndb/src/ndbapi/TransporterFacade.cpp`

**Changed lines:**
```diff
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+      m_poll_owner_region(nullptr),
+#endif
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  m_poll_owner_region = NdbMutex_CreateSerializedRegion();
+#endif
+
-      bool res = clnt->is_locked_for_poll();
-      assert(clnt->check_if_locked() == res);
-      if (res) {
+      const bool client_locked = clnt->is_locked_for_poll();
+      assert(clnt->check_if_locked() == client_locked);
+      if (client_locked) {
+#endif
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  NdbMutex_DestroySerializedRegion(m_poll_owner_region);
-    while (true)  //(m_poll_owner != NULL)
+    while (true)  //(m_poll_owner != nullptr)
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  // We 'own' the poll lock even if we do not hold the poll_mutex itself
+  NdbMutex_EnterSerializedRegion(m_poll_owner_region);
+#endif
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+      NdbMutex_LeaveSerializedRegion(m_poll_owner_region);
+#endif
+/**
+ * Note that it is a requirement that we check that 'clnt' is not yet
+ * 'is_locked_for_poll()' before we ::lock_client(), else it may deadlock.
+ */
- * and how ::open_clnt() synchronize its set of enabled nodes. */
+ * and how ::open_clnt() synchronize its set of enabled nodes.
+ */
```

### File: `storage/ndb/src/ndbapi/TransporterFacade.hpp`

**Changed lines:**
```diff
+
+#ifdef NDB_MUTEX_DEADLOCK_DETECTOR
+  /**
+   * The poll owner locks the trp_clients delivered to in the delivery order.
+   * Deadlocks are avoided as there is only a single poll_owner at any time.
+   * However, the poll-owner does not hold the poll_mutex while being the
+   * poll-owner. Thus the DEADLOCK_DETECTOR is not able to detect this
+   * deadlock protection by traversing its internal lock-graphs.
+   *
+   * We need to make the DEADLOCK_DETECTOR aware of the pseudo lock
+   * being held by inserting a 'mutex_state' representing the poll-right
+   * protection when the 'right' is owned.
+   */
+  struct ndb_mutex_state *m_poll_owner_region;
+#endif
+
```
