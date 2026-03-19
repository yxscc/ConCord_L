# Patch Context: MYSQL-GH-bf737d87e964

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bf737d87e9648a182aef5ed015620f70d1851dfc

### Commit Message
```
[PATCH] Bug#28550736 RACE CONDITION ON VIEW_CHANGE_NOTIFIER

Since multiple pieces of code now call and use the current view
changing notification service, its unique and centralized nature was
causing minor issues.
Such issues included waiting and timing out for a view that was
already delivered on error branches.

This code was now refactored, and when waiting on a view you use a
local object registered in a central list.

Other minor improvements in terms of logging were added.
---
 .../r/gr_applier_early_failure.result         |  6 --
 ...r_exit_state_action_on_member_expel.result |  1 -
 ...xit_state_action_on_recovery_stage0.result |  1 -
 ...ajority_loss_restored_after_timeout.result |  1 -
 .../group_replication/r/gr_psi_keys.result    |  1 +
 .../r/gr_recovery_no_donors.result            |  2 +-
 ...ngle_primary_member_on_status_check.result |  1 -
 .../gr_skip_wait_for_view_modification.result |  2 +-
 ..._suspect_member_resumes_after_expel.result |  1 -
 .../t/gr_applier_early_failure.test           |  8 --
 .../gr_exit_state_action_on_member_expel.test |  1 -
 ..._exit_state_action_on_recovery_stage0.test |  1 -
 ..._majority_loss_restored_after_timeout.test |  1 -
 .../t/gr_recovery_no_donors.test              |  2 +-
 ...single_primary_member_on_status_check.test |  1 -
 .../t/gr_skip_wait_for_view_modification.test |  2 +-
 ...gr_suspect_member_resumes_after_expel.test |  1 -
 plugin/group_replication/include/applier.h    | 14 +++-
 .../include/gcs_event_handlers.h              |  3 -
 .../include/gcs_operations.h                  | 46 ++++++++++-
 .../include/gcs_view_modification_notifier.h  | 16 ----
 plugin/group_replication/include/plugin.h     |  1 -
 plugin/group_replication/include/plugin_psi.h |  1 +
 plugin/group_replication/src/applier.cc       | 28 ++++---
 .../src/gcs_event_handlers.cc                 | 22 ++---
 .../group_replication/src/gcs_operations.cc   | 81 +++++++++++++++++--
 .../src/gcs_view_modification_notifier.cc     | 22 +---
```

### File: `mysql-test/suite/group_replication/r/gr_applier_early_failure.result`

**Changed lines:**
```diff
-SET SESSION sql_log_bin = 0;
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
-SET SESSION sql_log_bin = 1;
-SET SESSION sql_log_bin = 0;
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
-SET SESSION sql_log_bin = 1;
```

### File: `mysql-test/suite/group_replication/r/gr_exit_state_action_on_member_expel.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/r/gr_exit_state_action_on_recovery_stage0.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/r/gr_majority_loss_restored_after_timeout.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/r/gr_psi_keys.result`

**Changed lines:**
```diff
+wait/synch/rwlock/group_rpl/RWLOCK_gcs_operations_view_change_observers	YES	YES	singleton	0	NULL
```

### File: `mysql-test/suite/group_replication/r/gr_recovery_no_donors.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
+call mtr.add_suppression("While leaving the group due to a stop, shutdown or failure there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/r/gr_single_primary_member_on_status_check.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead *");
```

### File: `mysql-test/suite/group_replication/r/gr_skip_wait_for_view_modification.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
+call mtr.add_suppression("While leaving the group due to a stop, shutdown or failure there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/r/gr_suspect_member_resumes_after_expel.result`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_applier_early_failure.test`

**Changed lines:**
```diff
-SET SESSION sql_log_bin = 0;
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
-SET SESSION sql_log_bin = 1;
-
-SET SESSION sql_log_bin = 0;
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
-SET SESSION sql_log_bin = 1;
-
```

### File: `mysql-test/suite/group_replication/t/gr_exit_state_action_on_member_expel.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_exit_state_action_on_recovery_stage0.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_majority_loss_restored_after_timeout.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_recovery_no_donors.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
+call mtr.add_suppression("While leaving the group due to a stop, shutdown or failure there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_single_primary_member_on_status_check.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead *");
```

### File: `mysql-test/suite/group_replication/t/gr_skip_wait_for_view_modification.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
+call mtr.add_suppression("While leaving the group due to a stop, shutdown or failure there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `mysql-test/suite/group_replication/t/gr_suspect_member_resumes_after_expel.test`

**Changed lines:**
```diff
-call mtr.add_suppression("On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details");
```

### File: `plugin/group_replication/include/applier.h`

**Changed lines:**
```diff
+#include "plugin/group_replication/include/gcs_operations.h"
-  virtual void kill_pending_transactions(bool set_read_mode,
-                                         bool threaded_sql_session) = 0;
+  virtual void kill_pending_transactions(
+      bool set_read_mode, bool threaded_sql_session,
+      Gcs_operations::enum_leave_state leave_state,
+      Plugin_gcs_view_modification_notifier *view_notifier) = 0;
+    @param leave_state           the result of the leave attempt
+    @param view_notifier         the view notification object
-  void kill_pending_transactions(bool set_read_mode, bool threaded_sql_session);
+  void kill_pending_transactions(
+      bool set_read_mode, bool threaded_sql_session,
+      Gcs_operations::enum_leave_state leave_state,
+      Plugin_gcs_view_modification_notifier *view_notifier);
```

### File: `plugin/group_replication/include/gcs_event_handlers.h`

**Changed lines:**
```diff
-                            Plugin_gcs_view_modification_notifier *vc_notifier,
-  Plugin_gcs_view_modification_notifier *view_change_notifier;
-
```

### File: `plugin/group_replication/include/gcs_operations.h`

**Changed lines:**
```diff
+#include "plugin/group_replication/include/gcs_view_modification_notifier.h"
+    @param[in] view_notifier  A view change notifier to know the response
+
-      const Gcs_control_event_listener &control_event_listener);
+      const Gcs_control_event_listener &control_event_listener,
+      Plugin_gcs_view_modification_notifier *view_notifier);
+    @param[in] view_notifier  A view change notifier to know the response.
+                              Pass a null pointer if you don't want to wait
+
-  enum_leave_state leave();
+  enum_leave_state leave(Plugin_gcs_view_modification_notifier *view_notifier);
+
+  /**
+    Notify all listeners that a view changed.
+  */
+  void notify_of_view_change_end();
+
+  /**
+    Notify all listeners that a view was canceled.
+
+    @param[in] errnr  The error associated to this view
+  */
+  void notify_of_view_change_cancellation(
+      int errnr = GROUP_REPLICATION_CONFIGURATION_ERROR);
+
+  /**
+    Checks if the view modification is a injected one.
+
+    @return
+      @retval true  if the current view modification is a injected one
+      @retval false otherwise
+   */
+  bool is_injected_view_modification();
+
+  /**
+    Removes the notifier from the list
+  */
+  void remove_view_notifer(
+      Plugin_gcs_view_modification_notifier *view_notifier);
+  /** Was this view change injected */
+  bool injected_view_modification;
+  /** List of associated view change notifiers waiting */
+  std::list<Plugin_gcs_view_modification_notifier *> view_change_notifier_list;
+
+  /** Lock for the list of waiters on a view change */
+  Checkable_rwlock *view_observers_lock;
```

### File: `plugin/group_replication/include/gcs_view_modification_notifier.h`

**Changed lines:**
```diff
-  /**
-    Signals that a injected view modification, usually to
-    unblock a group that did lost majority, is about to start.
-   */
-  void start_injected_view_modification();
-
-  /**
-    Checks if the view modification is a injected one.
-
-    @return
-      @retval true  if the current view modification is a injected one
-      @retval false otherwise
-   */
-  bool is_injected_view_modification();
-
-  bool injected_view_modification;
```

### File: `plugin/group_replication/include/plugin.h`

**Changed lines:**
```diff
-extern Plugin_gcs_view_modification_notifier *view_change_notifier;
```

### File: `plugin/group_replication/include/plugin_psi.h`

**Changed lines:**
```diff
+    key_GR_RWLOCK_gcs_operations_view_change_observers,
```

### File: `plugin/group_replication/src/applier.cc`

**Changed lines:**
```diff
-  if (view_change_notifier != NULL &&
-      !view_change_notifier->is_view_modification_ongoing()) {
-    view_change_notifier->start_view_modification();
-  }
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+  Plugin_gcs_view_modification_notifier view_change_notifier;
+
+  view_change_notifier.start_view_modification();
+
+  Gcs_operations::enum_leave_state leave_state =
+      gcs_module->leave(&view_change_notifier);
-  switch (state) {
+  switch (leave_state) {
-  kill_pending_transactions(set_read_mode, false);
+  kill_pending_transactions(set_read_mode, false, leave_state,
+                            &view_change_notifier);
-void Applier_module::kill_pending_transactions(bool set_read_mode,
-                                               bool threaded_sql_session) {
+void Applier_module::kill_pending_transactions(
+    bool set_read_mode, bool threaded_sql_session,
+    Gcs_operations::enum_leave_state leave_state,
+    Plugin_gcs_view_modification_notifier *view_notifier) {
-  if (view_change_notifier != NULL) {
+  if (Gcs_operations::ERROR_WHEN_LEAVING != leave_state &&
+      Gcs_operations::ALREADY_LEFT != leave_state) {
-    if (view_change_notifier->wait_for_view_modification()) {
+    if (view_notifier->wait_for_view_modification()) {
+  gcs_module->remove_view_notifer(view_notifier);
```

### File: `plugin/group_replication/src/gcs_event_handlers.cc`

**Changed lines:**
```diff
-    Plugin_gcs_view_modification_notifier *vc_notifier,
-      view_change_notifier(vc_notifier),
-    view_change_notifier->cancel_view_modification(
+    gcs_module->notify_of_view_change_cancellation(
-      view_change_notifier->cancel_view_modification();
+      gcs_module->notify_of_view_change_cancellation();
-    if (view_change_notifier->is_injected_view_modification())
-      view_change_notifier->end_view_modification();
+    if (gcs_module->is_injected_view_modification())
+      gcs_module->notify_of_view_change_end();
-    if (!error) applier_module->kill_pending_transactions(true, true);
+    if (!error)
+      applier_module->kill_pending_transactions(
+          true, true, Gcs_operations::ALREADY_LEFT, nullptr);
-      view_change_notifier->cancel_view_modification(error);
+      gcs_module->notify_of_view_change_cancellation(error);
-    view_change_notifier->end_view_modification();
+    gcs_module->notify_of_view_change_end();
-    view_change_notifier->end_view_modification();
+    gcs_module->notify_of_view_change_end();
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+  Gcs_operations::enum_leave_state state = gcs_module->leave(nullptr);
```

### File: `plugin/group_replication/src/gcs_operations.cc`

**Changed lines:**
```diff
+      injected_view_modification(false),
+#endif
+  );
+  view_observers_lock = new Checkable_rwlock(
+#ifdef HAVE_PSI_INTERFACE
+      key_GR_RWLOCK_gcs_operations_view_change_observers
+  delete view_observers_lock;
-    const Gcs_control_event_listener &control_event_listener) {
+    const Gcs_control_event_listener &control_event_listener,
+    Plugin_gcs_view_modification_notifier *view_notifier) {
+  view_observers_lock->wrlock();
+  injected_view_modification = false;
+  view_change_notifier_list.push_back(view_notifier);
+  view_observers_lock->unlock();
-Gcs_operations::enum_leave_state Gcs_operations::leave() {
+Gcs_operations::enum_leave_state Gcs_operations::leave(
+    Plugin_gcs_view_modification_notifier *view_notifier) {
+
+  view_observers_lock->wrlock();
+  injected_view_modification = false;
+  if (nullptr != view_notifier)
+    view_change_notifier_list.push_back(view_notifier);
+  view_observers_lock->unlock();
+
+void Gcs_operations::notify_of_view_change_end() {
+  view_observers_lock->rdlock();
+  for (Plugin_gcs_view_modification_notifier *view_notifier :
+       view_change_notifier_list) {
+    view_notifier->end_view_modification();
+  }
+  view_observers_lock->unlock();
+}
+
+void Gcs_operations::notify_of_view_change_cancellation(int error) {
+  view_observers_lock->rdlock();
+  for (Plugin_gcs_view_modification_notifier *view_notifier :
+       view_change_notifier_list) {
+    view_notifier->cancel_view_modification(error);
+  }
+  view_observers_lock->unlock();
+}
+
+bool Gcs_operations::is_injected_view_modification() {
+  view_observers_lock->rdlock();
+  bool result = injected_view_modification;
+  view_observers_lock->unlock();
+  return result;
+}
+
+void Gcs_operations::remove_view_notifer(
... (truncated)
```

### File: `plugin/group_replication/src/gcs_view_modification_notifier.cc`

**Changed lines:**
```diff
-    : view_changing(false),
-      cancelled_view_change(false),
-      injected_view_modification(false),
-      error(0) {
+    : view_changing(false), cancelled_view_change(false), error(0) {
-  injected_view_modification = false;
-void Plugin_gcs_view_modification_notifier::start_injected_view_modification() {
-  mysql_mutex_lock(&wait_for_view_mutex);
-  view_changing = true;
-  cancelled_view_change = false;
-  injected_view_modification = true;
-  error = 0;
-  mysql_mutex_unlock(&wait_for_view_mutex);
-}
-
-bool Plugin_gcs_view_modification_notifier::is_injected_view_modification() {
-  mysql_mutex_lock(&wait_for_view_mutex);
-  bool result = injected_view_modification;
-  mysql_mutex_unlock(&wait_for_view_mutex);
-  return result;
-}
-
```

### File: `plugin/group_replication/src/group_actions/group_action_coordinator.cc`

**Changed lines:**
```diff
-  if (view_change_notifier != NULL &&
-      !view_change_notifier->is_view_modification_ongoing()) {
-    view_change_notifier->start_view_modification();
-  }
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+  Plugin_gcs_view_modification_notifier view_change_notifier;
+  view_change_notifier.start_view_modification();
+  Gcs_operations::enum_leave_state leave_state =
+      gcs_module->leave(&view_change_notifier);
-  switch (state) {
+  switch (leave_state) {
-  if (view_change_notifier != NULL) {
+  if (Gcs_operations::ERROR_WHEN_LEAVING != leave_state &&
+      Gcs_operations::ALREADY_LEFT != leave_state) {
-    if (view_change_notifier->wait_for_view_modification()) {
+    if (view_change_notifier.wait_for_view_modification()) {
+  gcs_module->remove_view_notifer(&view_change_notifier);
```

### File: `plugin/group_replication/src/plugin.cc`

**Changed lines:**
```diff
+    gcs_module->remove_view_notifer(view_change_notifier);
+  gcs_module->remove_view_notifer(view_change_notifier);
-    Gcs_operations::enum_leave_state state = gcs_module->leave();
+    Gcs_operations::enum_leave_state state =
+        gcs_module->leave(view_change_notifier);
-        goto bypass_message;
+        break;
-    LogPluginErr(log_severity, errcode);
-  bypass_message:
-    // Wait anyway
-    LogPluginErr(INFORMATION_LEVEL, ER_GRP_RPL_WAITING_FOR_VIEW_UPDATE);
-    if (view_change_notifier->wait_for_view_modification()) {
-      LogPluginErr(WARNING_LEVEL,
-                   ER_GRP_RPL_TIMEOUT_RECEIVING_VIEW_CHANGE_ON_SHUTDOWN);
+    if (errcode) LogPluginErr(log_severity, errcode);
+
+    if (!errcode || ER_GRP_RPL_SERVER_IS_ALREADY_LEAVING == errcode) {
+      LogPluginErr(INFORMATION_LEVEL, ER_GRP_RPL_WAITING_FOR_VIEW_UPDATE);
+      if (view_change_notifier->wait_for_view_modification()) {
+        LogPluginErr(WARNING_LEVEL,
+                     ER_GRP_RPL_TIMEOUT_RECEIVING_VIEW_CHANGE_ON_SHUTDOWN);
+      }
+    gcs_module->remove_view_notifer(view_change_notifier);
-    gcs_module->leave();
+    gcs_module->leave(nullptr);
-      applier_module, recovery_module, view_change_notifier, compatibility_mgr,
+      applier_module, recovery_module, compatibility_mgr,
-  if (gcs_module->join(*events_handler, *events_handler))
+  if (gcs_module->join(*events_handler, *events_handler, view_change_notifier))
```

### File: `plugin/group_replication/src/plugin_handlers/group_partition_handling.cc`

**Changed lines:**
```diff
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+  Gcs_operations::enum_leave_state state = gcs_module->leave(nullptr);
```

### File: `plugin/group_replication/src/plugin_handlers/primary_election_utils.cc`

**Changed lines:**
```diff
-  if (view_change_notifier != NULL &&
-      !view_change_notifier->is_view_modification_ongoing()) {
-    view_change_notifier->start_view_modification();
-  }
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+
+  Plugin_gcs_view_modification_notifier view_change_notifier;
+  view_change_notifier.start_view_modification();
+  Gcs_operations::enum_leave_state leave_state =
+      gcs_module->leave(&view_change_notifier);
-  switch (state) {
+  switch (leave_state) {
-  if (view_change_notifier != NULL) {
+  if (Gcs_operations::ERROR_WHEN_LEAVING != leave_state &&
+      Gcs_operations::ALREADY_LEFT != leave_state) {
-    if (view_change_notifier->wait_for_view_modification()) {
+    if (view_change_notifier.wait_for_view_modification()) {
+  gcs_module->remove_view_notifer(&view_change_notifier);
```

### File: `plugin/group_replication/src/plugin_psi.cc`

**Changed lines:**
```diff
+    key_GR_RWLOCK_gcs_operations_view_change_observers,
+    {&key_GR_RWLOCK_gcs_operations_view_change_observers,
+     "RWLOCK_gcs_operations_view_change_observers", PSI_FLAG_SINGLETON, 0,
+     PSI_DOCUMENT_ME},
```

### File: `plugin/group_replication/src/recovery.cc`

**Changed lines:**
```diff
-  if (view_change_notifier != NULL &&
-      !view_change_notifier->is_view_modification_ongoing()) {
-    view_change_notifier->start_view_modification();
-  }
-  Gcs_operations::enum_leave_state state = gcs_module->leave();
+  Plugin_gcs_view_modification_notifier view_change_notifier;
+  view_change_notifier.start_view_modification();
+  Gcs_operations::enum_leave_state leave_state =
+      gcs_module->leave(&view_change_notifier);
-  switch (state) {
+  switch (leave_state) {
-  if (view_change_notifier != NULL) {
+  if (Gcs_operations::ERROR_WHEN_LEAVING != leave_state &&
+      Gcs_operations::ALREADY_LEFT != leave_state) {
-    if (view_change_notifier->wait_for_view_modification()) {
+    if (view_change_notifier.wait_for_view_modification()) {
+  gcs_module->remove_view_notifer(&view_change_notifier);
```

### File: `share/errmsg-utf8.txt`

**Changed lines:**
```diff
-  eng "On shutdown there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details"
+  eng "While leaving the group due to a stop, shutdown or failure there was a timeout receiving a view change. This can lead to a possible inconsistent state. Check the log for more details"
-  eng "Member is OFFLINE, it is not possible to force a new group membership"
+  eng "Member is not ONLINE, it is not possible to force a new group membership"
+ER_GRP_RPL_FORCE_MEMBERS_WHEN_LEAVING
+  eng "A request to force a new group membership was issued when the member is leaving the group."
+
```
