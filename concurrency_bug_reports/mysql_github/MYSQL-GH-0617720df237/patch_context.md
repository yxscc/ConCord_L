# Patch Context: MYSQL-GH-0617720df237

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/0617720df23765bcdaa0d6e0a849a088a1c48619

### Commit Message
```
[PATCH] Bug#29607570 ASSERT M_OPEN_COUNT <= 1 FAILS AT
 PFS_END_FILE_CLOSE_WAIT_V1 - lock order

Update lock order API to match changes to Performance Schema API.

RB: 22952
---
 sql/debug_lock_order.cc | 20 ++++++++++++++++++--
 1 file changed, 18 insertions(+), 2 deletions(-)
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-      See comment in pfs_get_thread_file_descriptor_locker_v1().
+      See comment in pfs_get_thread_file_descriptor_locker_v2().
+static void lo_start_file_rename_wait(PSI_file_locker *locker,
+                                      size_t count MY_ATTRIBUTE((unused)),
+                                      const char *old_name,
+                                      const char *new_name,
+                                      const char *src_file, uint src_line) {
+  LO_file_locker *lo_locker = reinterpret_cast<LO_file_locker *>(locker);
+  DBUG_ASSERT(lo_locker != nullptr);
+  PSI_file_locker *chain_locker = lo_locker->m_chain_locker;
+
+  if ((g_file_chain != nullptr) && (chain_locker != nullptr)) {
+    g_file_chain->start_file_rename_wait(chain_locker, count, old_name,
+                                         new_name, src_file, src_line);
+  }
+}
+
-PSI_file_service_v1 LO_file = {
+PSI_file_service_v2 LO_file = {
+    lo_start_file_rename_wait,
```
