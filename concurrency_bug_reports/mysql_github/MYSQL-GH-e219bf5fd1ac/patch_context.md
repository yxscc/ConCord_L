# Patch Context: MYSQL-GH-e219bf5fd1ac

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/e219bf5fd1ace87283a1b253db768379b36d3d89

### Commit Message
```
[PATCH] Bug#35728261 	Autotest testNodeRestart -n
 WatchdogSlowShutdown T1 fails occasionally

Context:
Data nodes has a mechanism (implemented in
ErrorReporter.cpp :: prepare_to_crash) to prevent multiple threads to
start processing the crash handling in parallel. That works for ndbmtd,
where we can have multiple threads crashing at the same time, but for
ndbd case the prepare_to_crash function is empty since there is only
one exec thread. But, in addition to exec threads, the watchdog thread
can also start the crash handling, if this thread 'crash' at same time
as the exec thread we can have both threads trying to start the crash
handling in parallel.

Problem:
TestNodeRestart -n WatchdogSlowShutdown fail in .2ndbd due to
a race between the Watchdog thread and the signal exec thread trying
to start a crash handling in parallel.

Solution:
Singlethreaded version of prepare_to_crash changed in order to ensure
that, if both Watchdog and exec thread crash 'at same time', only one
thread (the first one) proceed with the crash handling, the second one
is stopped immediately.

This patch also fixes an issue in the FastScheduler implementation
of traceDumpGetJam() used by the watchdog thread when it is the first
thread to start the crash handling. Function uses a local
EmulatedJamBuffer that is not set in the watchdog thread.

Change-Id: I5c9ffb6d06bf74cd38b65268171ed9c9718265e4
---
 storage/ndb/src/kernel/error/ErrorReporter.cpp |  6 ++++++
 storage/ndb/src/kernel/vm/Emulator.cpp         |  3 +++
 storage/ndb/src/kernel/vm/Emulator.hpp         |  3 +++
 storage/ndb/src/kernel/vm/FastScheduler.cpp    |  6 +++---
 storage/ndb/src/kernel/vm/SimulatedBlock.cpp   | 14 +++++++++++---
 5 files changed, 26 insertions(+), 6 deletions(-)
```

### File: `storage/ndb/src/kernel/error/ErrorReporter.cpp`

**Changed lines:**
```diff
+   *
+   * In singlethreaded case first call of prepare_to_crash does nothing.
+   * In the second call we ensure that, if there are two threads (watchdog
+   * and signal execution) processing the crash handling in parallel,
+   * only one thread (the first one) will proceed with the crash
+   * handling, the second one will stop immediately.
```

### File: `storage/ndb/src/kernel/vm/Emulator.cpp`

**Changed lines:**
```diff
+  m_st_jam_buffer = 0;
+  m_st_jam_buffer = jamBuffer;
+  m_st_jam_buffer = 0;
```

### File: `storage/ndb/src/kernel/vm/Emulator.hpp`

**Changed lines:**
```diff
+  // Single threaded only
+  EmulatedJamBuffer *m_st_jam_buffer;
+
```

### File: `storage/ndb/src/kernel/vm/FastScheduler.cpp`

**Changed lines:**
```diff
-  const EmulatedJamBuffer *jamBuffer = NDB_THREAD_TLS_JAM;
-  thrdTheEmulatedJam = jamBuffer->theEmulatedJam;
-  thrdTheEmulatedJamIndex = jamBuffer->theEmulatedJamIndex;
+  thrdTheEmulatedJam = globalEmulatorData.m_st_jam_buffer->theEmulatedJam;
+  thrdTheEmulatedJamIndex =
+      globalEmulatorData.m_st_jam_buffer->theEmulatedJamIndex;
```

### File: `storage/ndb/src/kernel/vm/SimulatedBlock.cpp`

**Changed lines:**
```diff
- * Add a stub for this function since we have some code in ErrorReporter.cpp
- * that needs this function, it's only really needed for ndbmtd, so need an
- * empty function in ndbd.
+ * Function for ndbd only. ndbmtd version of this function
+ * is implemented in ErrorReporter.cpp
+
+  static bool crash_handling_started = false;
+  if (!first_phase) {
+    if (crash_handling_started) {
+      /* Someone else handling the crash, exit now */
+      my_thread_exit(nullptr);
+    }
+    crash_handling_started = true;
+  }
```
