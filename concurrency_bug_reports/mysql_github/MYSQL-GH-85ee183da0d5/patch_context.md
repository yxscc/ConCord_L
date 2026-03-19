# Patch Context: MYSQL-GH-85ee183da0d5

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/85ee183da0d54d888ffa8fc85d4d201ebc1006ab

### Commit Message
```
[PATCH] BUG#28922713: LOCAL_MEMBER_INFO UPDATE PROCEDURE MAY CAUSE
 HEAP-USE-AFTER-FREE

After code inspection it was detected that the current update
procedure of local_member_info, a global variable in Group
Replication plugin, may cause heap-use-after-free on concurrent
accesses to the variable.

To avoid the above issue the local_member_info global variable, once
instantiated is never deleted, instead it is updated, being all its
accesses controlled by a mutex.
Also Mutex_autolock class was replaced by Mutex_lock class.
---
 .../group_replication/r/gr_psi_keys.result    |   1 +
 .../group_replication/include/member_info.h   |  74 +++++++-
 plugin/group_replication/include/plugin_psi.h |   1 +
 .../group_replication/include/plugin_utils.h  |  18 --
 .../include/recovery_state_transfer.h         |   2 +
 .../src/delayed_plugin_initialization.cc      |   3 +-
 plugin/group_replication/src/member_info.cc   | 177 +++++++++++++++---
 plugin/group_replication/src/plugin.cc        |  51 ++---
 .../plugin_handlers/stage_monitor_handler.cc  |  15 +-
 plugin/group_replication/src/plugin_psi.cc    |   4 +
 .../group_replication/src/ps_information.cc   |  17 +-
 .../src/recovery_state_transfer.cc            |  14 +-
 .../group_replication_member_info-t.cc        |  11 +-
 13 files changed, 287 insertions(+), 101 deletions(-)
```

### File: `mysql-test/suite/group_replication/r/gr_psi_keys.result`

**Changed lines:**
```diff
+wait/synch/mutex/group_rpl/LOCK_group_member_info_update_lock	YES	YES	singleton	0	NULL
```

### File: `plugin/group_replication/include/member_info.h`

**Changed lines:**
```diff
+    @param[in] psi_mutex_key_arg                      mutex key
-                    uint member_weight_arg, uint lower_case_table_names_arg);
+                    uint member_weight_arg, uint lower_case_table_names_arg,
+                    PSI_mutex_key psi_mutex_key_arg =
+                        key_GR_LOCK_group_member_info_update_lock);
+   * @param[in] psi_mutex_key_arg                      mutex key
-  Group_member_info(const uchar *data, size_t len);
+  Group_member_info(const uchar *data, size_t len,
+                    PSI_mutex_key psi_mutex_key_arg =
+                        key_GR_LOCK_group_member_info_update_lock);
+  /**
+    Update Group_member_info.
+
+    @param[in] hostname_arg                           member hostname
+    @param[in] port_arg                               member port
+    @param[in] uuid_arg                               member uuid
+    @param[in] write_set_extraction_algorithm         write set extraction
+    algorithm
+    @param[in] gcs_member_id_arg                      member GCS member
+    identifier
+    @param[in] status_arg                             member Recovery status
+    @param[in] member_version_arg                     member version
+    @param[in] gtid_assignment_block_size_arg         member gtid assignment
+    block size
+    @param[in] role_arg                               member role within the
+    group
+    @param[in] in_single_primary_mode                 is member in single mode
+    @param[in] has_enforces_update_everywhere_checks  has member enforce update
+    check
+    @param[in] member_weight_arg                      member_weight
+    @param[in] lower_case_table_names_arg             lower case table names
+   */
+  void update(char *hostname_arg, uint port_arg, char *uuid_arg,
+              int write_set_extraction_algorithm,
+              const std::string &gcs_member_id_arg,
+              Group_member_info::Group_member_status status_arg,
+              Member_version &member_version_arg,
+              ulonglong gtid_assignment_block_size_arg,
+              Group_member_info::Group_member_role role_arg,
+              bool in_single_primary_mode,
+              bool has_enforces_update_everywhere_checks,
+              uint member_weight_arg, uint lower_case_table_names_arg);
+
-  const std::string &get_hostname();
+  std::string get_hostname();
-  const std::string &get_uuid();
+  std::string get_uuid();
-  const Gcs_member_identifier &get_gcs_member_id();
+  Gcs_member_identifier get_gcs_member_id();
-  const Member_version &get_member_version();
... (truncated)
```

### File: `plugin/group_replication/include/plugin_psi.h`

**Changed lines:**
```diff
+    key_GR_LOCK_group_member_info_update_lock,
```

### File: `plugin/group_replication/include/plugin_utils.h`

**Changed lines:**
```diff
-class Mutex_autolock {
- public:
-  Mutex_autolock(mysql_mutex_t *arg) : ptr_mutex(arg) {
-    DBUG_ENTER("Mutex_autolock::Mutex_autolock");
-
-    DBUG_ASSERT(arg != NULL);
-
-    mysql_mutex_lock(ptr_mutex);
-    DBUG_VOID_RETURN;
-  }
-  ~Mutex_autolock() { mysql_mutex_unlock(ptr_mutex); }
-
- private:
-  mysql_mutex_t *ptr_mutex;
-  Mutex_autolock(Mutex_autolock const &);  // no copies permitted
-  void operator=(Mutex_autolock const &);
-};
-
```

### File: `plugin/group_replication/include/recovery_state_transfer.h`

**Changed lines:**
```diff
+  /* The selected donor member hostname */
+  std::string selected_donor_hostname;
```

### File: `plugin/group_replication/src/delayed_plugin_initialization.cc`

**Changed lines:**
```diff
+#include "mutex_lock.h"
-    Mutex_autolock auto_lock_mutex(get_plugin_running_lock());
+    MUTEX_LOCK(lock, get_plugin_running_lock());
```

### File: `plugin/group_replication/src/member_info.cc`

**Changed lines:**
```diff
+#include "mutex_lock.h"
+
-    uint lower_case_table_names_arg)
+    uint lower_case_table_names_arg, PSI_mutex_key psi_mutex_key_arg)
-      primary_election_running(false) {
+      primary_election_running(false),
+      psi_mutex_key(psi_mutex_key_arg) {
+  mysql_mutex_init(psi_mutex_key, &update_lock, MY_MUTEX_INIT_FAST);
-      primary_election_running(other.is_primary_election_running()) {
+      primary_election_running(other.is_primary_election_running()),
+      psi_mutex_key(other.psi_mutex_key) {
+  mysql_mutex_init(psi_mutex_key, &update_lock, MY_MUTEX_INIT_FAST);
-Group_member_info::Group_member_info(const uchar *data, size_t len)
+Group_member_info::Group_member_info(const uchar *data, size_t len,
+                                     PSI_mutex_key psi_mutex_key_arg)
-      primary_election_running(false) {
+      primary_election_running(false),
+      psi_mutex_key(psi_mutex_key_arg) {
+  mysql_mutex_init(psi_mutex_key, &update_lock, MY_MUTEX_INIT_FAST);
+  mysql_mutex_destroy(&update_lock);
+void Group_member_info::update(
+    char *hostname_arg, uint port_arg, char *uuid_arg,
+    int write_set_extraction_algorithm_arg,
+    const std::string &gcs_member_id_arg,
+    Group_member_info::Group_member_status status_arg,
+    Member_version &member_version_arg,
+    ulonglong gtid_assignment_block_size_arg,
+    Group_member_info::Group_member_role role_arg, bool in_single_primary_mode,
+    bool has_enforces_update_everywhere_checks, uint member_weight_arg,
+    uint lower_case_table_names_arg) {
+  MUTEX_LOCK(lock, &update_lock);
+
+  hostname.assign(hostname_arg);
+  port = port_arg;
+  uuid.assign(uuid_arg);
+  status = status_arg;
+  write_set_extraction_algorithm = write_set_extraction_algorithm_arg;
+  gtid_assignment_block_size = gtid_assignment_block_size_arg;
+  unreachable = false;
+  role = role_arg;
+  conflict_detection_enable = !in_single_primary_mode;
+  member_weight = member_weight_arg;
+  lower_case_table_names = lower_case_table_names_arg;
+  group_action_running = false;
+  primary_election_running = false;
+
+  executed_gtid_set.clear();
+  retrieved_gtid_set.clear();
+
+  delete gcs_member_id;
... (truncated)
```

### File: `plugin/group_replication/src/plugin.cc`

**Changed lines:**
```diff
+#include "mutex_lock.h"
-  Mutex_autolock auto_lock_mutex(&plugin_running_mutex);
+  MUTEX_LOCK(lock, &plugin_running_mutex);
-  /*
-    To avoid leaving a invalid pointer on Group_member_info_manager,
-    first we update the local member information on group_member_mgr,
-    and only then we delete and update the local_member_info.
-  */
-  Group_member_info *local_member_info_tmp = new Group_member_info(
-      hostname, port, uuid, write_set_extraction_algorithm,
-      gcs_local_member_identifier, Group_member_info::MEMBER_OFFLINE,
-      local_member_plugin_version, gtid_assignment_block_size_var,
-      Group_member_info::MEMBER_ROLE_SECONDARY, single_primary_mode_var,
-      enforce_update_everywhere_checks_var, member_weight_var,
-      gr_lower_case_table_names);
+  // Initialize or update local_member_info.
+  if (local_member_info != NULL) {
+    local_member_info->update(
+        hostname, port, uuid, write_set_extraction_algorithm,
+        gcs_local_member_identifier, Group_member_info::MEMBER_OFFLINE,
+        local_member_plugin_version, gtid_assignment_block_size_var,
+        Group_member_info::MEMBER_ROLE_SECONDARY, single_primary_mode_var,
+        enforce_update_everywhere_checks_var, member_weight_var,
+        gr_lower_case_table_names);
+  } else {
+    local_member_info = new Group_member_info(
+        hostname, port, uuid, write_set_extraction_algorithm,
+        gcs_local_member_identifier, Group_member_info::MEMBER_OFFLINE,
+        local_member_plugin_version, gtid_assignment_block_size_var,
+        Group_member_info::MEMBER_ROLE_SECONDARY, single_primary_mode_var,
+        enforce_update_everywhere_checks_var, member_weight_var,
+        gr_lower_case_table_names);
+  }
-  if (group_member_mgr != NULL) group_member_mgr->update(local_member_info_tmp);
+  if (group_member_mgr != NULL) group_member_mgr->update(local_member_info);
-    group_member_mgr = new Group_member_info_manager(local_member_info_tmp);
-  // Update local_member_info
-  delete local_member_info;
-  local_member_info = local_member_info_tmp;
+    group_member_mgr = new Group_member_info_manager(local_member_info);
-  LogPluginErr(
-      INFORMATION_LEVEL, ER_GRP_RPL_MEMBER_CONF_INFO, get_server_id(),
-      (local_member_info != NULL) ? local_member_info->get_uuid().c_str()
-                                  : "NULL",
-      single_primary_mode_var ? "true" : "false", auto_increment_increment_var);
+  LogPluginErr(INFORMATION_LEVEL, ER_GRP_RPL_MEMBER_CONF_INFO, get_server_id(),
+               local_member_info->get_uuid().c_str(),
+               single_primary_mode_var ? "true" : "false",
+               auto_increment_increment_var);
-  Mutex_autolock auto_lock_mutex(&plugin_running_mutex);
... (truncated)
```

### File: `plugin/group_replication/src/plugin_handlers/stage_monitor_handler.cc`

**Changed lines:**
```diff
+#include "mutex_lock.h"
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-  Mutex_autolock auto_lock_mutex(&stage_monitor_lock);
+  MUTEX_LOCK(lock, &stage_monitor_lock);
-}
+}
```

### File: `plugin/group_replication/src/plugin_psi.cc`

**Changed lines:**
```diff
+    key_GR_LOCK_group_member_info_update_lock,
+    {&key_GR_LOCK_group_member_info_update_lock,
+     "LOCK_group_member_info_update_lock", PSI_FLAG_SINGLETON, 0,
+     PSI_DOCUMENT_ME},
```

### File: `plugin/group_replication/src/ps_information.cc`

**Changed lines:**
```diff
-  callbacks.set_member_id(callbacks.context, *member_info->get_uuid().c_str(),
-                          member_info->get_uuid().length());
+  std::string uuid(member_info->get_uuid());
+  callbacks.set_member_id(callbacks.context, *uuid.c_str(), uuid.length());
-  callbacks.set_member_host(callbacks.context,
-                            *member_info->get_hostname().c_str(),
-                            member_info->get_hostname().length());
+  std::string hostname(member_info->get_hostname());
+  callbacks.set_member_host(callbacks.context, *hostname.c_str(),
+                            hostname.length());
-  callbacks.set_member_id(callbacks.context, *member_info->get_uuid().c_str(),
-                          member_info->get_uuid().length());
+  std::string uuid(member_info->get_uuid());
+  callbacks.set_member_id(callbacks.context, *uuid.c_str(), uuid.length());
-    if (local_member_info &&
-        !local_member_info->get_uuid().compare(member_info->get_uuid()) &&
+    if (local_member_info && !local_member_info->get_uuid().compare(uuid) &&
```

### File: `plugin/group_replication/src/recovery_state_transfer.cc`

**Changed lines:**
```diff
+  selected_donor_hostname.clear();
-    string m_uuid = member->get_uuid();
+    string m_uuid(member->get_uuid());
-  char *hostname = const_cast<char *>(selected_donor->get_hostname().c_str());
+  /*
+    selected_donor->get_hostname(), from Group_member_info, returns
+    a string copy which is only valid in this stack lifespan. Since
+    the below hostname pointer will be passed all the way down to
+    recovery channel lex_mi->host, we need to keep its memory
+    attached to this object, more precisely to
+    selected_donor_hostname class member.
+  */
+  selected_donor_hostname.assign(selected_donor->get_hostname());
+  char *hostname = const_cast<char *>(selected_donor_hostname.c_str());
```

### File: `unittest/gunit/group_replication/group_replication_member_info-t.cc`

**Changed lines:**
```diff
-        lower_case_table_names);
+        lower_case_table_names, PSI_NOT_INSTRUMENTED);
-  Group_member_info decoded_local_node(&encoded->front(), encoded->size());
+  Group_member_info decoded_local_node(&encoded->front(), encoded->size(),
+                                       PSI_NOT_INSTRUMENTED);
-        lower_case_table_names);
+        lower_case_table_names, PSI_NOT_INSTRUMENTED);
-      lower_case_table_names);
+      lower_case_table_names, PSI_NOT_INSTRUMENTED);
-      lower_case_table_names);
+      lower_case_table_names, PSI_NOT_INSTRUMENTED);
```
