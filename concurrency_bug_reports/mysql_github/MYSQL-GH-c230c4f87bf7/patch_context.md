# Patch Context: MYSQL-GH-c230c4f87bf7

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c230c4f87bf79bc59bacc01f01e0ca8e8a66e18d

### Commit Message
```
[PATCH] LOCK_ORDER

Refreshed mysql-test/lock_order_dependencies.txt with current code.

Approved by: Georgi Kodinov <georgi.kodinov@oracle.com>
---
 mysql-test/lock_order_dependencies.txt        | 1336 +++++++++++++----
 mysql-test/suite/lock_order/r/cycle.result    |    7 +
 .../suite/lock_order/t/cycle-master.opt       |    2 +
 mysql-test/suite/lock_order/t/cycle.test      |   12 +
 sql/debug_lock_order.cc                       |    2 +-
 5 files changed, 1025 insertions(+), 334 deletions(-)
```

### File: `mysql-test/lock_order_dependencies.txt`

**Changed lines:**
```diff
+
+ARC FROM "mutex/group_rpl/GCS_Gcs_xcom_interface::m_wait_for_ssl_init_mutex" TO "mutex/group_rpl/GCS_Gcs_xcom_engine::m_wait_for_notification_mutex"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "cond/group_rpl/COND_group_action_coordinator_thread"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread_end"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_primary_election_action_notification"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_primary_election_running_flag"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "rwlock/group_rpl/RWLOCK_gcs_operations" OP "R"
+ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread_end"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/group_rpl/LOCK_certification_info"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/group_rpl/LOCK_group_member_info_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/innodb/rw_lock_debug_mutex"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/innodb/trx_mutex"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/DEBUG_SYNC::mutex"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/LOCK_plugin"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "rwlock/group_rpl/RWLOCK_certifier_stable_gtid_set" OP "W"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "sxlock/innodb/lock_sys_global_rw_lock" OP "X"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/tina"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/TINA_SHARE::mutex"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK::mutex"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK_open"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_open"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_table_cache"
+ARC FROM "mutex/group_rpl/LOCK_clone_donor_list" TO "mutex/group_rpl/LOCK_group_member_info_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/group_rpl/LOCK_group_member_info_manager_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/group_rpl/LOCK_group_member_info_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/innodb/rw_lock_debug_mutex"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/innodb/trx_mutex"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/innodb/trx_pool_mutex"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/innodb/trx_sys_mutex"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/DEBUG_SYNC::mutex"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_plugin"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_replica_list"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_status"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_thd_list"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_thd_remove"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_thread_ids"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/LOCK_transaction_cache"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/THD::LOCK_current_cond"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/THD::LOCK_query_plan"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/THD::LOCK_thd_data"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/sql/THD::LOCK_thd_query"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "rwlock/group_rpl/RWLOCK_group_event_observation_list" OP "W"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "rwlock/group_rpl/RWLOCK_transaction_observation_list" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "rwlock/sql/Trans_delegate::lock" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_clone_query" TO "rwlock/session/LOCK_srv_session_collection" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_clone_read_mode" TO "cond/group_rpl/COND_session_thread_method_exec"
+ARC FROM "mutex/group_rpl/LOCK_clone_read_mode" TO "cond/sql/MDL_context::COND_wait_status"
+ARC FROM "mutex/group_rpl/LOCK_clone_read_mode" TO "mutex/group_rpl/LOCK_primary_election_secondary_process_run"
+ARC FROM "mutex/group_rpl/LOCK_clone_read_mode" TO "mutex/group_rpl/LOCK_session_thread_method_exec"
... (truncated)
```

### File: `mysql-test/suite/lock_order/r/cycle.result`

**Changed lines:**
```diff
+INSTALL PLUGIN connection_control SONAME 'connection_control.xxx';;
+call mtr.add_suppression("Plugin Rewriter reported:");
+INSTALL PLUGIN rewriter SONAME 'rewriter.xxx';;
+UNINSTALL PLUGIN rewriter;
+Warnings:
+Warning	1620	Plugin is busy and will be uninstalled on shutdown
+UNINSTALL PLUGIN connection_control;
```

### File: `mysql-test/suite/lock_order/t/cycle-master.opt`

**Changed lines:**
```diff
+$CONNECTION_CONTROL_PLUGIN_OPT
+$REWRITER_OPT
```

### File: `mysql-test/suite/lock_order/t/cycle.test`

**Changed lines:**
```diff
+--replace_regex /\.so|\.dll/.xxx/
+--eval INSTALL PLUGIN connection_control SONAME '$CONNECTION_CONTROL_PLUGIN';
+
+call mtr.add_suppression("Plugin Rewriter reported:");
+
+--replace_regex /\.so|\.dll/.xxx/
+--eval INSTALL PLUGIN rewriter SONAME '$REWRITER';
+
+UNINSTALL PLUGIN rewriter;
+
+UNINSTALL PLUGIN connection_control;
+
```

### File: `sql/debug_lock_order.cc`

**Changed lines:**
```diff
-#define LO_MAX_COND_CLASS 100
+#define LO_MAX_COND_CLASS 150
```
