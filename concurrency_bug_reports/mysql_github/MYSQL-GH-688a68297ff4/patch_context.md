# Patch Context: MYSQL-GH-688a68297ff4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/688a68297ff4327afd58fce692f8821663c2b23f

### Commit Message
```
[PATCH] Bug#35072139: InnoDB: Remove extra support for FusionIO

 The Fusion IO had products that were available in 2012-2014 had atomic
 write feature. As they no longer exist and no other disk devices
 support such feature, we just drop it.

Change-Id: Id7357fcb6f28baf6a24fa4c1a88e384bbbbbad4c
---
 share/messages_to_error_log.txt       |   2 +-
 storage/innobase/clone/clone0apply.cc |   3 +-
 storage/innobase/fil/fil0fil.cc       |  93 ++++------------------
 storage/innobase/fsp/fsp0sysspace.cc  |  25 +-----
 storage/innobase/include/fil0fil.h    |  16 +---
 storage/innobase/include/fsp0file.h   |   8 --
 storage/innobase/os/os0file.cc        | 108 ++------------------------
 storage/innobase/srv/srv0start.cc     |  20 +----
 8 files changed, 30 insertions(+), 245 deletions(-)
```

### File: `share/messages_to_error_log.txt`

**Changed lines:**
```diff
-ER_IB_MSG_830
+OBSOLETE_ER_IB_MSG_830
```

### File: `storage/innobase/clone/clone0apply.cc`

**Changed lines:**
```diff
-    bool atomic = false;
-          encryption_ptr, file_meta->m_space_id, flags, atomic, punch_hole);
+          encryption_ptr, file_meta->m_space_id, flags, punch_hole);
```

### File: `storage/innobase/fil/fil0fil.cc`

**Changed lines:**
```diff
-  @param[in]    atomic_write    true if the file has atomic write enabled
-                                        bool punch_hole, bool atomic_write,
+                                        bool punch_hole,
-#ifdef UNIV_LINUX
-
-#include <sys/ioctl.h>
-
-/** FusionIO atomic write control info */
-#define DFS_IOCTL_ATOMIC_WRITE_SET _IOW(0x95, 2, uint)
-
-/** Try and enable FusionIO atomic writes.
-@param[in] file         OS file handle
-@return true if successful */
-bool fil_fusionio_enable_atomic_write(pfs_os_file_t file) {
-  if (srv_unix_file_flush_method == SRV_UNIX_O_DIRECT) {
-    uint atomic = 1;
-
-    ut_a(file.m_file != -1);
-
-    if (ioctl(file.m_file, DFS_IOCTL_ATOMIC_WRITE_SET, &atomic) != -1) {
-      return true;
-    }
-  }
-
-  return false;
-}
-#endif /* UNIV_LINUX */
-
-@param[in]      atomic_write    true if the file has atomic write enabled
-                                   bool punch_hole, bool atomic_write,
-                                   page_no_t max_pages) {
+                                   bool punch_hole, page_no_t max_pages) {
-  file.atomic_write = atomic_write;
-
-@param[in]      atomic_write    true if the file has atomic write enabled
-                      bool is_raw, bool atomic_write, page_no_t max_pages) {
+                      bool is_raw, page_no_t max_pages) {
-                            IORequest::is_punch_hole_supported(), atomic_write,
-                            max_pages);
+                            IORequest::is_punch_hole_supported(), max_pages);
-                                bool &atomic_write, bool &punch_hole) {
+                                bool &punch_hole) {
-  atomic_write = false;
-  const auto sz = ulonglong{size * page_size.physical()};
+  const uint64_t size_in_bytes = uint64_t{size} * page_size.physical();
-      ret = posix_fallocate(file.m_file, 0, sz);
+      ret = posix_fallocate(file.m_file, 0, size_in_bytes);
-      if (type == FIL_TYPE_TEMPORARY ||
-          fil_fusionio_enable_atomic_write(file)) {
-        atomic_write = true;
... (truncated)
```

### File: `storage/innobase/fsp/fsp0sysspace.cc`

**Changed lines:**
```diff
-
-#ifdef UNIV_LINUX
-    /* Note: This should really be per node and not per
-    tablespace because a tablespace can contain multiple
-    files (nodes). The implication is that all files of
-    the tablespace should be on the same medium. */
-
-    if (fil_fusionio_enable_atomic_write(it->m_handle)) {
-      if (dblwr::is_enabled()) {
-        ib::info(ER_IB_MSG_456) << "FusionIO atomic IO enabled,"
-                                   " disabling the double write buffer";
-
-        dblwr::g_mode = dblwr::Mode::OFF;
-      }
-
-      it->m_atomic_write = true;
-    } else {
-      it->m_atomic_write = false;
-    }
-#else
-    it->m_atomic_write = false;
-#endif /* UNIV_LINUX */
-                         it->m_type != SRV_NOT_RAW, it->m_atomic_write,
-                         max_size)) {
+                         it->m_type != SRV_NOT_RAW, max_size)) {
```

### File: `storage/innobase/include/fil0fil.h`

**Changed lines:**
```diff
-  /** whether atomic write is enabled for this file */
-  bool atomic_write;
-
-@param[in]      atomic_write    true if the file has atomic write enabled
-                                    bool atomic_write,
-#ifdef UNIV_LINUX
-/**
-Try and enable FusionIO atomic writes.
-@param[in] file         OS file handle
-@return true if successful */
-[[nodiscard]] bool fil_fusionio_enable_atomic_write(pfs_os_file_t file);
-#endif /* UNIV_LINUX */
-
-@param[out]     atomic_write    if atomic write is used
-    bool &atomic_write, bool &punch_hole);
+    bool &punch_hole);
```

### File: `storage/innobase/include/fsp0file.h`

**Changed lines:**
```diff
-        m_atomic_write(),
-        m_atomic_write(),
-        m_atomic_write(file.m_atomic_write),
-    m_atomic_write = file.m_atomic_write;
-
-  /** true if atomic writes enabled for this file */
-  bool m_atomic_write;
-
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
-/** Disk sector size of aligning write buffer for DIRECT_IO */
-static ulint os_io_ptr_align = UNIV_SECTOR_SIZE;
-
-  return (static_cast<byte *>(ut_align(block->m_ptr, os_io_ptr_align)));
+  return (static_cast<byte *>(ut_align(block->m_ptr, UNIV_SECTOR_SIZE)));
-      static_cast<byte *>(ut_align(block->m_ptr, os_io_ptr_align));
+      static_cast<byte *>(ut_align(block->m_ptr, UNIV_SECTOR_SIZE));
-  encrypted_page = static_cast<byte *>(ut_align(block->m_ptr, os_io_ptr_align));
+  encrypted_page =
+      static_cast<byte *>(ut_align(block->m_ptr, UNIV_SECTOR_SIZE));
-  if (n <= BUFFER_BLOCK_SIZE - os_io_ptr_align) {
+  if (n <= BUFFER_BLOCK_SIZE - UNIV_SECTOR_SIZE) {
-    buf_ptr = static_cast<byte *>(ut_align(block->m_ptr, os_io_ptr_align));
+    buf_ptr = static_cast<byte *>(ut_align(block->m_ptr, UNIV_SECTOR_SIZE));
-    buf_ptr = static_cast<byte *>(ut::aligned_alloc(n, os_io_ptr_align));
+    buf_ptr = static_cast<byte *>(ut::aligned_alloc(n, UNIV_SECTOR_SIZE));
-#endif /* !UNIV_HOTBACKUP*/
-#ifdef UNIV_LINUX
-
-/** Max disk sector size */
-static const ulint MAX_SECTOR_SIZE = 4096;
-
-/**
-Try and get the FusionIO sector size. */
-void os_fusionio_get_sector_size() {
-  if (srv_unix_file_flush_method == SRV_UNIX_O_DIRECT ||
-      srv_unix_file_flush_method == SRV_UNIX_O_DIRECT_NO_FSYNC) {
-    ulint sector_size = UNIV_SECTOR_SIZE;
-    char *path = srv_data_home;
-    os_file_t check_file;
-    byte *block_ptr;
-    char current_dir[3];
-    char *dir_end;
-    ulint dir_len;
-    ulint check_path_len;
-    char *check_file_name;
-    ssize_t ret;
-
-    /* If the srv_data_home is empty, set the path to
-    current dir. */
-    if (*path == 0) {
-      current_dir[0] = FN_CURLIB;
-      current_dir[1] = FN_LIBCHAR;
-      current_dir[2] = 0;
-      path = current_dir;
-    }
-
-    /* Get the path of data file */
-    dir_end = strrchr(path, OS_PATH_SEPARATOR);
-    dir_len = dir_end ? dir_end - path : strlen(path);
... (truncated)
```

### File: `storage/innobase/srv/srv0start.cc`

**Changed lines:**
```diff
-  bool atomic_write;
-  /* Check if this file supports atomic write. */
-#ifdef UNIV_LINUX
-  if (!dblwr::is_enabled()) {
-    atomic_write = fil_fusionio_enable_atomic_write(fh);
-  } else {
-    atomic_write = false;
-  }
-#else
-  atomic_write = false;
-#endif /* UNIV_LINUX */
-
-    if (fil_node_create(file_name, n_pages, space, false, atomic_write) ==
-        nullptr) {
+    if (fil_node_create(file_name, n_pages, space, false) == nullptr) {
-
-  } else {
-    auto &file = space->files.front();
-
-    file.atomic_write = atomic_write;
```
