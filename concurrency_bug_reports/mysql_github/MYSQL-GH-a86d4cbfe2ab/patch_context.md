# Patch Context: MYSQL-GH-a86d4cbfe2ab

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a86d4cbfe2ab924bc741fdb1db9f784aeb663b00

### Commit Message
```
[PATCH] BUG#31069563: CORRUPTION MEMORY ON CONCURRENT STOP GROUP
 REPLICATION AND RECOVERY

Recovery state transfer has a pointer for a member that will be the
donor on recovery.

Due the possible parallelism of recovery with a call to UNINSTALL GROUP
REPLICATION can produce strange behaviors.

Now we keep memory local on recovery state transfer to prevent access to
invalid memory.

RB: 24171
---
 plugin/group_replication/include/member_info.h |  9 ++++++++-
 plugin/group_replication/src/member_info.cc    | 18 +++++++++++++++++-
 .../src/recovery_state_transfer.cc             | 16 ++++++++++++++--
 3 files changed, 39 insertions(+), 4 deletions(-)
```

### File: `plugin/group_replication/include/member_info.h`

**Changed lines:**
```diff
-  void update(char *hostname_arg, uint port_arg, char *uuid_arg,
+  void update(const char *hostname_arg, uint port_arg, const char *uuid_arg,
+  /**
+    Update Group_member_info.
+
+    @param other source of the copy
+    */
+  void update(Group_member_info &other);
+
```

### File: `plugin/group_replication/src/member_info.cc`

**Changed lines:**
```diff
-    char *hostname_arg, uint port_arg, char *uuid_arg,
+    const char *hostname_arg, uint port_arg, const char *uuid_arg,
+void Group_member_info::update(Group_member_info &other) {
+  Member_version other_member_version = other.get_member_version();
+
+  update(
+      other.get_hostname().c_str(), other.get_port(), other.get_uuid().c_str(),
+      other.get_write_set_extraction_algorithm(),
+      other.get_gcs_member_id().get_member_id(), other.get_recovery_status(),
+      other_member_version, other.get_gtid_assignment_block_size(),
+      other.get_role(),
+      other.get_configuration_flags() | CNF_SINGLE_PRIMARY_MODE_F,
+      other.get_configuration_flags() | CNF_ENFORCE_UPDATE_EVERYWHERE_CHECKS_F,
+      other.get_member_weight(), other.get_lower_case_table_names(),
+      other.get_default_table_encryption(),
+      other.get_recovery_endpoints().c_str());
+}
+
```

### File: `plugin/group_replication/src/recovery_state_transfer.cc`

**Changed lines:**
```diff
+  delete selected_donor;
+  selected_donor = nullptr;
+  delete selected_donor;
+    delete selected_donor;
-      selected_donor = member;
+      if (selected_donor != nullptr) {
+        selected_donor->update(*member);
+      } else {
+        selected_donor = new Group_member_info(*member);
+      }
-    selected_donor = suitable_donors.back();
+    if (selected_donor != nullptr) {
+      selected_donor->update(*suitable_donors.back());
+    } else {
+      selected_donor = new Group_member_info(*suitable_donors.back());
+    }
```
