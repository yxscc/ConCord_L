# Patch Context: MYSQL-GH-6c6c96e69084

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6c6c96e6908481752cda7dd883c70c4255a2a1fe

### Commit Message
```
[PATCH] WL#9090 Reimplement SHOW PROCESSLIST - lock order updates

Approved by: Marc Alff <marc.alff@oracle.com>
---
 include/mysql/psi/psi_thread.h |  2 +-
 sql/debug_lock_order.cc        | 45 ++++++++++++++++++----------------
 2 files changed, 25 insertions(+), 22 deletions(-)
```

### File: `include/mysql/psi/psi_thread.h`

**Changed lines:**
```diff
-  The most current version is @c PSI_THREAD_VERSION_3
+  The most current version is @c PSI_THREAD_VERSION_4
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-                                     LO_thread *thread);
+                                     LO_thread *thread) override;
-                                     LO_thread *thread);
+                                     LO_thread *thread) override;
-                                     LO_thread *thread);
+                                     LO_thread *thread) override;
-                          int src_line);
+                          int src_line) override;
-                          int src_line);
+                          int src_line) override;
-  virtual bool set_unlocked(PSI_rwlock_operation op);
+  virtual bool set_unlocked(PSI_rwlock_operation op) override;
-  virtual PSI_rwlock_operation get_state() const;
+  virtual PSI_rwlock_operation get_state() const override;
-  virtual const char *get_state_name() const;
+  virtual const char *get_state_name() const override;
-                          int src_line);
+                          int src_line) override;
-                          int src_line);
+                          int src_line) override;
-  virtual bool set_unlocked(PSI_rwlock_operation op);
+  virtual bool set_unlocked(PSI_rwlock_operation op) override;
-  virtual PSI_rwlock_operation get_state() const;
+  virtual PSI_rwlock_operation get_state() const override;
-  virtual const char *get_state_name() const;
+  virtual const char *get_state_name() const override;
-                          int src_line);
+                          int src_line) override;
-                          int src_line);
+                          int src_line) override;
-  virtual bool set_unlocked(PSI_rwlock_operation op);
+  virtual bool set_unlocked(PSI_rwlock_operation op) override;
-  virtual PSI_rwlock_operation get_state() const;
+  virtual PSI_rwlock_operation get_state() const override;
-  virtual const char *get_state_name() const;
+  virtual const char *get_state_name() const override;
-static void lo_set_thread_peer_port(PSI_thread *, uint port) {
+static void lo_set_thread_peer_port(PSI_thread *thread, uint port) {
-PSI_thread_service_v3 LO_thread_v3 = {lo_register_thread,
+PSI_thread_service_v4 LO_thread_v4 = {lo_register_thread,
+                                      lo_set_thread_peer_port,
-      return &LO_thread_v3;
+      return nullptr;
+    case PSI_THREAD_VERSION_4:
+      return &LO_thread_v4;
```
