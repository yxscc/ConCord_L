# Patch Context: MYSQL-GH-1dec2d25b0c5

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/1dec2d25b0c510086774c673945c23c8cda7a0bc

### Commit Message
```
[PATCH] Bug#35916912 Performance degradation from 8.0.30 onwards
 related to performance_schema

This fix reduces performance overhead of the statement instrumentation,
in the performance_schema implementation.

Problem
=======

1)

The new g_telemetry global atomic pointer is not protected against false
sharing on the CPU cache line.

2)

The statement instrumentation makes unnecessary copies of MESSAGE_TEXT,
which is using 512 bytes, and is most of the time empty.

Fix
===

1)

Declared g_telemetry using a dedicated cache line, to avoid false sharing.

This helps because this atomic is expected to be "read only",
and will not change during the server lifetime except when installing
or uninstalling a telemetry component.

Keeping a shared copy in each CPU cache should reduce the atomic overhead.

2)

The diagnostics area has been fixed to keep track of the message text
length.

The performance schema instrumentation now only copies the message text
when it is not empty, saving overhead in memcpy().

The data layout in events_statements_current / history / history_long
has changed to improve data locality for other attributes,
and also reduce overhead in memcpy().

Change-Id: I6a80af3547e98eccbb1e39c806f603462b665cef
---
 sql/sql_error.cc                              | 10 +++++--
 sql/sql_error.h                               | 10 +++++++
 ...sql_server_telemetry_traces_service_imp.cc | 12 ++++-----
 ...ysql_server_telemetry_traces_service_imp.h |  4 ++-
 storage/perfschema/pfs.cc                     | 26 ++++++++++++++-----
 storage/perfschema/pfs_events_statements.cc   | 11 +++++++-
 storage/perfschema/pfs_events_statements.h    | 10 +++++--
 storage/perfschema/pfs_global.h               | 12 +++++++++
 storage/perfschema/table_events_statements.cc | 11 +++++---
 storage/perfschema/table_events_statements.h  |  1 +
 .../unittest/stub_server_telemetry.h          |  2 +-
 11 files changed, 87 insertions(+), 22 deletions(-)
```

### File: `sql/sql_error.cc`

**Changed lines:**
```diff
+  m_message_text_length = 0;
+  m_message_text_length = 0;
-  if (message_text)
+  if (message_text) {
-  else
+    m_message_text_length = strlen(m_message_text);
+  } else {
+    m_message_text_length = 0;
+  }
+  m_message_text_length = strlen(m_message_text);
```

### File: `sql/sql_error.h`

**Changed lines:**
```diff
+  uint message_text_length() const {
+    assert(m_status == DA_ERROR || m_status == DA_OK);
+    return m_message_text_length;
+  }
+
+  /**
+    Length, in bytes, of m_message_text.
+  */
+  uint m_message_text_length;
+
```

### File: `storage/perfschema/mysql_server_telemetry_traces_service_imp.cc`

**Changed lines:**
```diff
-std::atomic<telemetry_t *> g_telemetry = nullptr;
+PFS_ALIGNED PFS_cacheline_atomic_ptr<telemetry_t *> g_telemetry;
-  g_telemetry = nullptr;
+  g_telemetry.m_ptr = nullptr;
-  g_telemetry = nullptr;
+  g_telemetry.m_ptr = nullptr;
-  g_telemetry = telemetry;
+  g_telemetry.m_ptr = telemetry;
-  if (g_telemetry == telemetry) {
-    g_telemetry = nullptr;
+  if (g_telemetry.m_ptr == telemetry) {
+    g_telemetry.m_ptr = nullptr;
```

### File: `storage/perfschema/mysql_server_telemetry_traces_service_imp.h`

**Changed lines:**
```diff
+#include "pfs_global.h"
+
-extern std::atomic<telemetry_t *> g_telemetry;
+extern PFS_cacheline_atomic_ptr<telemetry_t *> g_telemetry;
```

### File: `storage/perfschema/pfs.cc`

**Changed lines:**
```diff
-  telemetry_t *actual_telemetry = g_telemetry.load();
+  telemetry_t *actual_telemetry = g_telemetry.m_ptr.load();
-    actual_telemetry = g_telemetry.load();
+    actual_telemetry = g_telemetry.m_ptr.load();
+      pfs->m_message_text_length = 0;
+        size_t message_text_length;
-            memcpy(pfs->m_message_text, da->message_text(), MYSQL_ERRMSG_SIZE);
-            pfs->m_message_text[MYSQL_ERRMSG_SIZE] = 0;
+            message_text_length = da->message_text_length();
+            if (message_text_length > 0) {
+              memcpy(pfs->m_message_text, da->message_text(),
+                     message_text_length);
+            }
+            pfs->m_message_text[message_text_length] = '\0';
+            pfs->m_message_text_length = message_text_length;
+
-            memcpy(pfs->m_message_text, da->message_text(), MYSQL_ERRMSG_SIZE);
-            pfs->m_message_text[MYSQL_ERRMSG_SIZE] = 0;
+            message_text_length = da->message_text_length();
+            if (message_text_length > 0) {
+              memcpy(pfs->m_message_text, da->message_text(),
+                     message_text_length);
+            }
+            pfs->m_message_text[message_text_length] = '\0';
+            pfs->m_message_text_length = message_text_length;
+
```

### File: `storage/perfschema/pfs_events_statements.cc`

**Changed lines:**
```diff
-  /* Copy all attributes except SQL TEXT and DIGEST */
+  /* Copy all attributes except SQL TEXT, DIGEST and MESSAGE_TEXT */
+
+  /* Copy MESSAGE_TEXT */
+  const uint message_text_length = source->m_message_text_length;
+
+  if (message_text_length > 0) {
+    memcpy(dest->m_message_text, source->m_message_text, message_text_length);
+  }
+  dest->m_message_text[message_text_length] = '\0';
+  dest->m_message_text_length = message_text_length;
```

### File: `storage/perfschema/pfs_events_statements.h`

**Changed lines:**
```diff
-  /** Diagnostics area, message text. */
-  char m_message_text[MYSQL_ERRMSG_SIZE + 1];
+
+  /**
+    Length of @c m_message_text.
+    This is placed __before__ m_message_text[], for data locality.
+  */
+  uint m_message_text_length;
+  /** Diagnostics area, message text. */
+  char m_message_text[MYSQL_ERRMSG_SIZE + 1];
```

### File: `storage/perfschema/pfs_global.h`

**Changed lines:**
```diff
+/**
+  An atomic<T> variable, guaranteed to be alone in a CPU cache line.
+  This is for performance, for variables accessed very frequently.
+*/
+template <class T>
+struct PFS_cacheline_atomic_ptr {
+  std::atomic<T> m_ptr;
+  char m_full_cache_line[PFS_CACHE_LINE_SIZE - sizeof(std::atomic<T>)];
+
+  PFS_cacheline_atomic_ptr() : m_ptr(nullptr) {}
+};
+
```

### File: `storage/perfschema/table_events_statements.cc`

**Changed lines:**
```diff
-  memcpy(m_row.m_message_text, statement->m_message_text,
-         sizeof(m_row.m_message_text));
+  m_row.m_message_text_length = statement->m_message_text_length;
+  if (m_row.m_message_text_length > 0) {
+    memcpy(m_row.m_message_text, statement->m_message_text,
+           m_row.m_message_text_length);
+  }
+  m_row.m_message_text[m_row.m_message_text_length] = '\0';
+
-          len = (uint)strlen(m_row.m_message_text);
+          len = m_row.m_message_text_length;
```

### File: `storage/perfschema/table_events_statements.h`

**Changed lines:**
```diff
+  uint m_message_text_length;
```

### File: `storage/perfschema/unittest/stub_server_telemetry.h`

**Changed lines:**
```diff
-std::atomic<telemetry_t *> g_telemetry = nullptr;
+PFS_cacheline_atomic_ptr<telemetry_t *> g_telemetry;
```
