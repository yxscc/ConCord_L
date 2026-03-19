# Patch Context: MYSQL-GH-a8d869c1b8b9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a8d869c1b8b979990be07d580a6a9cc0ff019d8b

### Commit Message
```
[PATCH] Bug#27880478 - DATA RACES IN MEB

The Thread Sanitizer of the GNU C/C++ compiler reported data races in
MEB during the execution of MTR tests invoking mysqlbackup. A data
race occurs when reading and writing of a variable (or a memory
location) by multiple threads yields different results depending on the
timing of the threads.

The Thread Sanitizer reports all data race conditions, but only some
of them are real bugs. A data race condition allows different execution
orders, but if all the possible executions yield a correct result,
then the data race condition is not a bug.

This patch removes the race conditions by adding new critical sections
in the MEB code for accessing variables shared by multiple threads.
The new critical sections are implemented either with the existing
mutexes or by introducing new mutexes for the new critical sections.
All the new critical sections are created by enclosing a segment of
existing code with mutex lock() and unlock() calls.

This patch does not change the functionality or printouts of MEB in
any way. The only goal of this patch is to remove all warnings given
by the Thread Sanitizer when the MTR tests of the meb suite are run
with mysqlbackup built with TSAN=1.

Review: 20472
---
 storage/innobase/fil/fil0fil.cc | 16 +++++++++++++--
 storage/innobase/os/os0file.cc  | 35 +++++++++++++++++++++++++++++++++
 2 files changed, 49 insertions(+), 2 deletions(-)
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
-  /** The fil_validate() call skip counter. Use a signed type
-  because of the race condition below. */
+/** The fil_validate() call skip counter. Use a signed type
+because of the race condition below. */
+#ifdef UNIV_HOTBACKUP
+  static meb::Mutex meb_mutex;
+
+  meb_mutex.lock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+    meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
+
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
+#ifdef UNIV_HOTBACKUP
+  static meb::Mutex meb_mutex;
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+    meb_mutex.lock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+    meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  static meb::Mutex meb_mutex;
+#endif /* UNIV_HOTBACKUP */
+
+#ifdef UNIV_HOTBACKUP
+  meb_mutex.lock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  static meb::Mutex meb_mutex;
+
+  meb_mutex.lock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  static meb::Mutex meb_mutex;
+
+  meb_mutex.lock();
+#endif /* UNIV_HOTBACKUP */
+#ifdef UNIV_HOTBACKUP
+  meb_mutex.unlock();
+#endif /* UNIV_HOTBACKUP */
```
