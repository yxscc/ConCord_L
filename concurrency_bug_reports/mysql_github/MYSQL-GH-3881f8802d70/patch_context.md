# Patch Context: MYSQL-GH-3881f8802d70

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3881f8802d701ceba58b07aa9d32ae90adb62a7f

### Commit Message
```
[PATCH] Bug#36259487 	InnoDB: OS_FILE_NORMAL and OS_FILE_AIO are
 very misleading

Symptom:
The use of `OS_FILE_NORMAL` leads to hard to debug performance regressions on Windows.

Root cause:
The `os_file_create_func()` function has an argument `purpose` that has two valid values: `OS_FILE_NORMAL` and `OS_FILE_AIO`. They are not documented and don't do what you would expect them to do.
This easily leads to confusion and very hard to pinpoint bugs. For example bug fixed with `Bug#36154818 	[InnoDB] Redolog files on Windows are not using Overlapped mode` fixed a huge regression.
The problem is that `OS_FILE_AIO` is in general the "normal" mode, and the `OS_FILE_NORMAL` should be used only if it is well documented and tested to be giving any advantage.
In general: this is Windows-only option. It does nothing for any other system.
`OS_FILE_AIO` opens file in Overlapped mode (with `FILE_FLAG_OVERLAPPED`). This causes most if not all calls to WriteFile and ReadFile to return FALSE and `GetLastError()` to return `ERROR_IO_PENDING` 997
"Overlapped I/O operation is in progress.". The user needs to call `GetOverlappedResult()` once the event passed in the `OVERLAPPED` structure gets signaled. On the other hand, if this flag is not specified on
CreateFile, then all file accesses are serialized in kernel, including IOs like `WriteFile`, `ReadFile`, but also `fsync()`, that is `FlushFileBuffers()`. This is a direct cause of the regression in the
Bug#36154818.
Historically the Overlapped mode was used for InnoDB AIO. The control flow was transferred to a io_handler thread that was waiting for a signaled event and was post-processing the finished IO.
A file opened with OS_FILE_AIO mode could only issue IOs with `os_aio()`. If need be, AIO_SYNC mode for `os_aio()` was used to make the call a blocking one.
A file opened in OS_FILE_NORMAL mode could only use `os_file_write()`/`os_file_read()`.
However, some time ago in `Bug #33840645 	InnoDB: AIO doesn't need SYNC queue` the logic of
```

### File: `share/messages_to_error_log.txt`

**Changed lines:**
```diff
-ER_IB_MSG_800
+OBSOLETE_ER_IB_MSG_800
```

### File: `storage/innobase/arch/arch0arch.cc`

**Changed lines:**
```diff
-  m_file =
-      os_file_create(innodb_arch_file_key, m_name_buf, option, OS_FILE_NORMAL,
-                     OS_CLONE_LOG_FILE, read_only, &success);
+  m_file = os_file_create(innodb_arch_file_key, m_name_buf, option,
+                          OS_CLONE_LOG_FILE, read_only, &success);
```

### File: `storage/innobase/arch/arch0page.cc`

**Changed lines:**
```diff
-  m_active_file =
-      os_file_create(innodb_arch_file_key, m_active_file_name, option,
-                     OS_FILE_NORMAL, OS_CLONE_LOG_FILE, false, &success);
+  m_active_file = os_file_create(innodb_arch_file_key, m_active_file_name,
+                                 option, OS_CLONE_LOG_FILE, false, &success);
-  m_durable_file =
-      os_file_create(innodb_arch_file_key, m_durable_file_name, option,
-                     OS_FILE_NORMAL, OS_CLONE_LOG_FILE, false, &success);
+  m_durable_file = os_file_create(innodb_arch_file_key, m_durable_file_name,
+                                  option, OS_CLONE_LOG_FILE, false, &success);
-                        OS_FILE_NORMAL, OS_CLONE_LOG_FILE, true, &success);
+                        OS_CLONE_LOG_FILE, true, &success);
-                     OS_FILE_NORMAL, OS_CLONE_LOG_FILE, true, &success);
+                     OS_CLONE_LOG_FILE, true, &success);
```

### File: `storage/innobase/buf/buf0dblwr.cc`

**Changed lines:**
```diff
-  file.m_pfs =
-      os_file_create(innodb_dblwr_file_key, file.m_name.c_str(), mode,
-                     OS_FILE_NORMAL, file_type, srv_read_only_mode, &success);
+  file.m_pfs = os_file_create(innodb_dblwr_file_key, file.m_name.c_str(), mode,
+                              file_type, srv_read_only_mode, &success);
```

### File: `storage/innobase/clone/clone0apply.cc`

**Changed lines:**
```diff
-        OS_FILE_OPEN | OS_FILE_ON_ERROR_NO_EXIT, OS_FILE_NORMAL,
+        OS_FILE_OPEN | OS_FILE_ON_ERROR_NO_EXIT,
```

### File: `storage/innobase/clone/clone0clone.cc`

**Changed lines:**
```diff
-                               OS_FILE_NORMAL, file_type, read_only, &success);
+                               file_type, read_only, &success);
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
-                       OS_FILE_AIO, OS_DATA_FILE, read_only_mode, &success);
+                       OS_DATA_FILE, read_only_mode, &success);
-                       OS_FILE_AIO, OS_DATA_FILE, read_only_mode, &success);
+                       OS_DATA_FILE, read_only_mode, &success);
-      path, OS_FILE_CREATE | OS_FILE_ON_ERROR_NO_EXIT, OS_FILE_NORMAL,
-      OS_DATA_FILE, srv_read_only_mode && (type != FIL_TYPE_TEMPORARY),
-      &success);
+      path, OS_FILE_CREATE | OS_FILE_ON_ERROR_NO_EXIT, OS_DATA_FILE,
+      srv_read_only_mode && (type != FIL_TYPE_TEMPORARY), &success);
```

### File: `storage/innobase/fsp/fsp0file.cc`

**Changed lines:**
```diff
-  m_handle =
-      os_file_create(innodb_data_file_key, m_filepath, m_open_flags,
-                     OS_FILE_NORMAL, OS_DATA_FILE, read_only_mode, &success);
+  m_handle = os_file_create(innodb_data_file_key, m_filepath, m_open_flags,
+                            OS_DATA_FILE, read_only_mode, &success);
```

### File: `storage/innobase/include/os0file.h`

**Changed lines:**
```diff
-/** We define always WIN_ASYNC_IO, and check at run-time whether
-the OS actually supports it: Win 95 does not, NT does. */
-#define WIN_ASYNC_IO
-
-
-/* Options for file_create */
-static const ulint OS_FILE_AIO = 61;
-static const ulint OS_FILE_NORMAL = 62;
+static const ulint OS_LOG_FILE_RESIZING = 102;
-static const ulint OS_BUFFERED_FILE = 102;
-
-static const ulint OS_CLONE_DATA_FILE = 103;
-static const ulint OS_CLONE_LOG_FILE = 104;
-
-/** Doublewrite files. */
-static const ulint OS_DBLWR_FILE = 105;
-
-/** Redo log archive file. */
-static const ulint OS_REDO_LOG_ARCHIVE_FILE = 105;
+static const ulint OS_BUFFERED_FILE = 103;
+static const ulint OS_CLONE_DATA_FILE = 104;
+static const ulint OS_CLONE_LOG_FILE = 105;
+static const ulint OS_DBLWR_FILE = 106;
-@param[in]      name            name of the file or path as a null-terminated
-                                string
-@param[in]      create_mode     create mode
-@param[in]      purpose         OS_FILE_AIO, if asynchronous, non-buffered I/O
-                                is desired, OS_FILE_NORMAL, if any normal file;
-                                NOTE that it also depends on type, os_aio_..
-                                and srv_.. variables whether we really use
-                                async I/O or unbuffered I/O: look in the
-                                function source code for the exact rules
-@param[in]      type            OS_DATA_FILE, OS_LOG_FILE etc.
-@param[in]      read_only       if true read only mode checks are enforced
-@param[in]      success         true if succeeded
+@param[in]      name              name of the file or path as a null-terminated
+                                  string
+@param[in]      create_mode       create mode
+@param[in]      purpose           OS_DATA_FILE, OS_LOG_FILE etc.
+@param[in]      read_only         if true read only mode checks are enforced
+@param[out]     success           true if succeeded
-                                                ulint purpose, ulint type,
-                                                bool read_only, bool *success);
+                                                ulint purpose, bool read_only,
+                                                bool *success);
-#define os_file_create(key, name, create, purpose, type, read_only, success) \
-  pfs_os_file_create_func(key, name, create, purpose, type, read_only,       \
-                          success, UT_LOCATION_HERE)
+#define os_file_create(key, name, create, purpose, read_only, success)    \
+  pfs_os_file_create_func(key, name, create, purpose, read_only, success, \
... (truncated)
```

### File: `storage/innobase/include/os0file.ic`

**Changed lines:**
```diff
-/** NOTE! Please use the corresponding macro os_file_create(), not directly
-this function!
-A performance schema wrapper function for os_file_create().
-Add instrumentation to monitor file creation/open.
-@param[in]      key             Performance Schema Key
-@param[in]      name            name of the file or path as a null-terminated
-                                string
-@param[in]      create_mode     create mode
-@param[in]      purpose         OS_FILE_AIO, if asynchronous, non-buffered I/O
-                                is desired, OS_FILE_NORMAL, if any normal file;
-                                NOTE that it also depends on type, os_aio_..
-                                and srv_.. variables whether we really us
-                                async I/O or unbuffered I/O: look in the
-                                function source code for the exact rules
-@param[in]      type            OS_DATA_FILE or OS_LOG_FILE
-@param[in]      read_only       if true read only mode checks are enforced
-@param[out]     success         true if succeeded
-@param[in]      src_location    location where func invoked
-@return own: handle to the file, not defined if error, error number
-can be retrieved with os_file_get_last_error */
-    ulint type, bool read_only, bool *success, ut::Location src_location) {
+    bool read_only, bool *success, ut::Location src_location) {
-  file =
-      os_file_create_func(name, create_mode, purpose, type, read_only, success);
+  file = os_file_create_func(name, create_mode, purpose, read_only, success);
```

### File: `storage/innobase/log/log0files_io.cc`

**Changed lines:**
```diff
-  /* Note on `OS_FILE_AIO` flag: We don't plan to execute asynchronous IOs on
-  redolog files, all access is through synchronous `os_file_io` calls. The
-  OS_FILE_AIO on Windows causes the file to be in the Overlapped IO mode. The
-  Overlapped IO only affects the low level kernel code, but at the higher level
-  of abstraction the `os_file_io` may need to use `GetOverlappedResult` to wait
-  for the operation to complete before returning, so from the point of view of
-  InnoDB the calls are blocking. All of the operations on redo log files
-  shouldn't really overlap in time, because all operations are done when holding
-  `log_sys->writer_mutex`. Except for `FlushFileBuffers`, which are called when
-  holding `log_sys->flusher_mutex`. On Windows not using Overlapped IO mode
-  means that concurrent synchronous IO requests are serialized on this file,
-  including `WriteFile` and `FlushFileBuffers` calls, which for good performance
-  we need to be executed concurrently. Not having file opened for Overlapped IO
-  mode is impacting performance on Windows very negatively, for example on
-  Sysbench TPCC workloads.
-  However, for non-Overlapped IO mode the `FlushFileBuffers` is not documented
-  to be serialized with other file operations, yet in current implementation it
-  is. And it makes sense, as it is kind of file operation even if it is not
-  listed explicitly on the list of methods that are serialized. So we don't
-  expect this to change and we consider it is a bug in the MSDN documentation
-  that `FlushFileBuffers` is not mentioned on these lists. */
-                     OS_FILE_AIO, OS_LOG_FILE, read_only, &m_is_open);
+                     OS_LOG_FILE, read_only, &m_is_open);
-                             OS_FILE_NORMAL, OS_LOG_FILE, false, &ret);
+                             OS_LOG_FILE_RESIZING, false, &ret);
-                             OS_FILE_NORMAL, OS_LOG_FILE, false, &ret);
+                             OS_LOG_FILE_RESIZING, false, &ret);
-  auto file =
-      os_file_create(innodb_log_file_key, file_path.c_str(), OS_FILE_OPEN,
-                     OS_FILE_NORMAL, OS_LOG_FILE, read_only, &ret);
+  auto file = os_file_create(innodb_log_file_key, file_path.c_str(),
+                             OS_FILE_OPEN, OS_LOG_FILE, read_only, &ret);
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
-#else /* !UNIV_HOTBACKUP */
+#else /* UNIV_HOTBACKUP */
-#endif /* !UNIV_HOTBACKUP */
+#endif /* UNIV_HOTBACKUP */
-#else
+#else  /* !UNIV_LINUX */
-#endif /* UNIV_LINUX */
+#endif /* !UNIV_LINUX */
-#else
+#else  /* _WIN32 */
-      nullptr,  // m_psi
-#endif
+      nullptr,            // m_psi
+#endif                    /* UNIV_PFS_IO */
-#ifdef WIN_ASYNC_IO
+#ifdef _WIN32
-#else
+#else  /* !_WIN32 && !LINUX_NATIVE_AIO */
-#endif /* WIN_ASYNC_IO */
+#endif /* !_WIN32 && !LINUX_NATIVE_AIO */
-#ifdef WIN_ASYNC_IO
+#ifdef _WIN32
-#endif /* WIN_ASYNC_IO */
-#ifdef _WIN32
-#endif /* LINUX_NATIV_AIO */
+#endif /* LINUX_NATIVE_AIO */
-#ifdef WIN_ASYNC_IO
+#ifdef _WIN32
-#endif /* WIN_ASYNC_IO */
+#endif /* _WIN32 */
-#else
+#else  /* !_WIN32 */
-#endif /* _WIN32 */
+#endif /* !_WIN32 */
-#else
+#else  /* !_WIN32 */
-#endif /* _WIN32 */
+#endif /* !_WIN32 */
-#ifdef WIN_ASYNC_IO
+#ifdef _WIN32
-#endif /* WIN_ASYNC_IO */
+#endif /* !_WIN32 && LINUX_NATIVE_AIO */
-#endif /* HAVE_FALLOC_PUNCH_HOLE_AND_KEEP_SIZE */
+#endif /* !HAVE_FALLOC_PUNCH_HOLE_AND_KEEP_SIZE && UNIV_SOLARIS */
-#else
+#else  /* !(HAVE_FDATASYNC && HAVE_DECL_FDATASYNC) */
-#endif
+#endif /* !(HAVE_FDATASYNC && HAVE_DECL_FDATASYNC) */
-                                  ulint purpose, ulint type, bool read_only,
+                                  ulint purpose, bool read_only,
... (truncated)
```

### File: `storage/innobase/srv/srv0start.cc`

**Changed lines:**
```diff
-                      OS_FILE_NORMAL, OS_DATA_FILE, srv_read_only_mode, &ret);
+                      OS_DATA_FILE, srv_read_only_mode, &ret);
-      OS_FILE_NORMAL, OS_DATA_FILE, srv_read_only_mode, &success);
+      OS_DATA_FILE, srv_read_only_mode, &success);
```

### File: `storage/innobase/trx/trx0purge.cc`

**Changed lines:**
```diff
-                     OS_FILE_NORMAL, OS_LOG_FILE, srv_read_only_mode, &ret);
+                     OS_LOG_FILE, srv_read_only_mode, &ret);
```

### File: `unittest/gunit/innodb/os0file-t.cc`

**Changed lines:**
```diff
-    test_file =
-        os_file_create_func(TEST_FILE_NAME, OS_FILE_CREATE, OS_FILE_NORMAL,
-                            OS_BUFFERED_FILE, false, &success);
+    test_file = os_file_create_func(TEST_FILE_NAME, OS_FILE_CREATE,
+                                    OS_BUFFERED_FILE, false, &success);
```
