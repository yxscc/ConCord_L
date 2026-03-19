# Patch Context: MYSQL-GH-cbe1ab8f9dc2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/cbe1ab8f9dc2819bdcd96c81b77db9bbd41f5003

### Commit Message
```
[PATCH] LOCK ORDER

Refresh mysql-test/lock_order_dependencies.txt with current code.

Approved by: Georgi Kodinov <georgi.kodinov@oracle.com>
---
 mysql-test/lock_order_dependencies.txt | 1059 +++++-------------------
 1 file changed, 189 insertions(+), 870 deletions(-)
```

### File: `mysql-test/lock_order_dependencies.txt`

**Changed lines:**
```diff
-
-ARC FROM "mutex/csv/tina" TO "file/csv/data"
-ARC FROM "mutex/group_rpl/GCS_Gcs_suspicions_manager::m_suspicions_mutex" TO "mutex/group_rpl/GCS_Gcs_async_buffer::m_free_buffer_mutex"
-ARC FROM "mutex/group_rpl/GCS_Gcs_suspicions_manager::m_suspicions_parameters_mutex" TO "mutex/group_rpl/GCS_Gcs_async_buffer::m_free_buffer_mutex"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "cond/group_rpl/COND_group_action_coordinator_thread"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread_end"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_multi_primary_action_notification"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_pipeline_continuation"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_primary_election_action_notification"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "mutex/group_rpl/LOCK_primary_election_running_flag"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_process" TO "rwlock/group_rpl/RWLOCK_gcs_operations" OP "R"
-ARC FROM "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread" TO "mutex/group_rpl/key_GR_LOCK_group_action_coordinator_thread_end"
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/Cost_constant_cache::LOCK_cost_const"
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/DEBUG_SYNC::mutex"
+ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/LOCK_slave_list"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_slave_list"
-ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/group_rpl/LOCK_group_member_info_update_lock"
-ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/group_rpl/LOCK_synchronized_queue"
-ARC FROM "mutex/group_rpl/LOCK_certifier_broadcast_run" TO "mutex/sql/THD::LOCK_thd_query"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/group_rpl/LOCK_clone_query"
+ARC FROM "mutex/group_rpl/LOCK_group_member_info_manager_update_lock" TO "cond/group_rpl/COND_session_thread_method_exec"
+ARC FROM "mutex/group_rpl/LOCK_group_member_info_manager_update_lock" TO "cond/group_rpl/COND_session_thread_run"
+ARC FROM "mutex/group_rpl/LOCK_group_member_info_manager_update_lock" TO "mutex/group_rpl/LOCK_session_thread_method_exec"
+ARC FROM "mutex/group_rpl/LOCK_group_member_info_manager_update_lock" TO "mutex/group_rpl/LOCK_session_thread_run"
+ARC FROM "mutex/group_rpl/LOCK_group_member_info_manager_update_lock" TO "mutex/group_rpl/LOCK_synchronized_queue"
-ARC FROM "mutex/group_rpl/LOCK_multi_primary_action_notification" TO "mutex/group_rpl/LOCK_pipeline_continuation"
+ARC FROM "mutex/group_rpl/LOCK_message_service_run" TO "mutex/group_rpl/LOCK_synchronized_queue"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "cond/group_rpl/COND_recovery_module_run"
+ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "cond/group_rpl/COND_message_service_run"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "cond/sql/Master_info::stop_cond"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "cond/sql/Relay_log_info::stop_cond"
+ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/group_rpl/LOCK_clone_handler_run"
+ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/group_rpl/LOCK_clone_query"
+ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/group_rpl/LOCK_message_service_run"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/group_rpl/LOCK_recovery"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/buf_pool_free_list_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/buf_pool_LRU_list_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/fil_system_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/flush_list_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/lock_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/purge_sys_pq_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/rw_lock_debug_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/srv_sys_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/trx_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/trx_sys_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/trx_undo_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/innodb/undo_space_rseg_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/mysqlx/broker_context_sync"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "mutex/sql/DEBUG_SYNC::mutex"
... (truncated)
```
