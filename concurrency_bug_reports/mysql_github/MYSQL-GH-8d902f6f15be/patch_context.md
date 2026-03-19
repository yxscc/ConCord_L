# Patch Context: MYSQL-GH-8d902f6f15be

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/8d902f6f15be8d566e3ce06db6742a4b218168dc

### Commit Message
```
[PATCH] Bug#37366607 	InnoDB: Simulated AIO handler is slow on older
 platforms on higher IO throughput

Symptom:
During high volume of AIO operations when Simulated AIO is used, the performance of IO is greatly decreased.

Root cause:
The `os_aio_simulated_handler` calls `SimulatedAIOHandler::select()` which indirectly calls `select_if_older()` which uses `std::chrono::steady_clock::now()` repeatedly for each of reserved slots, when
selecting a next IO to execute. On older platforms the `std::chrono::steady_clock::now()` causes a costly syscall, and as the `SimulatedAIOHandler::select()` is executed under the AIO::m_mutex, this greatly
reduces the IO concurrency and thus throughput.

Fix:
The `std::chrono::steady_clock::now()` is called once per `SimulatedAIOHandler::select()` call, before grabbing the AIO mutex.

Change-Id: Ifa8eabd43431ca3e537782ceb97a8b8705f3a1ec
---
 storage/innobase/os/os0file.cc | 88 ++++++++++++++--------------------
 1 file changed, 37 insertions(+), 51 deletions(-)
```

### File: `storage/innobase/os/os0file.cc`

**Changed lines:**
```diff
-      : m_oldest(),
-        m_n_elems(),
-        m_lowest_offset(std::numeric_limits<uint64_t>::max()),
-        m_array(array),
-        m_n_slots(),
-        m_segment(segment),
-        m_buf() {
+      : m_n_elems(), m_array(array), m_n_slots(), m_segment(segment), m_buf() {
-    m_oldest = std::chrono::seconds::zero();
-    m_lowest_offset = std::numeric_limits<uint64_t>::max();
+  @param[in] current_time Time of start of the slot selection.
-  bool select() {
-    if (!select_oldest()) {
-      return (select_lowest_offset());
+  bool select(std::chrono::steady_clock::time_point current_time) {
+    if (select_oldest(current_time)) {
+      return true;
-
-    return (true);
+    return select_lowest_offset();
-    m_lowest_offset = std::numeric_limits<uint64_t>::max();
+    auto lowest_offset = std::numeric_limits<uint64_t>::max();
-      if (slot->is_reserved && slot->offset < m_lowest_offset) {
+      if (slot->is_reserved && slot->offset < lowest_offset) {
-        m_lowest_offset = slot->offset;
+        lowest_offset = slot->offset;
-  /** Select the slot if it is older than the current oldest slot.
-  @param[in]    slot            The slot to check */
-  void select_if_older(Slot *slot) {
-    const auto time_diff =
-        std::max(std::chrono::steady_clock::now() - slot->reservation_time,
-                 std::chrono::steady_clock::duration{0});
-
-    if (time_diff >= std::chrono::seconds{2}) {
-      if ((time_diff > m_oldest) ||
-          (time_diff == m_oldest && slot->offset < m_lowest_offset)) {
-        /* Found an i/o request */
-        m_slots[0] = slot;
-
-        m_n_elems = 1;
+  /** Select the oldest slot in the array if there are any older than 2s.
+  @param[in] current_time Time of start of the slot selection.
+  @return true if any slot older than 2s is found */
+  bool select_oldest(std::chrono::steady_clock::time_point current_time) {
+    ut_ad(m_n_elems == 0);
-        m_oldest = time_diff;
+    ulint offset = m_n_slots * m_segment;
-        m_lowest_offset = slot->offset;
+    auto currrent_slot = m_array->at(offset);
+    Slot *oldest_slot = nullptr;
... (truncated)
```
