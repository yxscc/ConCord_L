# Patch Context: MYSQL-GH-65b413ff32ba

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/65b413ff32ba953cbe8b05e51ad5d8dddd6cdc5e

### Commit Message
```
[PATCH] LOCK_ORDER

Refresh mysql-test/lock_order_dependencies.txt
with current code.

Approved by: Georgi Kodinov <georgi.kodinov@oracle.com>
---
 mysql-test/lock_order_dependencies.txt | 950 ++++++++++++++++---------
 1 file changed, 603 insertions(+), 347 deletions(-)
```

### File: `mysql-test/lock_order_dependencies.txt`

**Changed lines:**
```diff
-
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/tina"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/TINA_SHARE::mutex"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "cond/group_rpl/COND_mysql_thread_handler_dispatcher_run"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK::mutex"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK_open"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/Cost_constant_cache::LOCK_cost_const"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/DEBUG_SYNC::mutex"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_connection_count"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_global_system_variables"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_open"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_plugin"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_replica_list"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_sql_rand"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_status"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_table_cache"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_thd_list"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_thd_remove"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_thread_ids"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_transaction_cache"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOG::LOCK_log"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_query_plan"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_thd_data"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_thd_protocol"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_thd_query"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_thd_sysvar"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/group_rpl/LOCK_mysql_thread_handler_dispatcher_run"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/group_rpl/LOCK_synchronized_queue"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/group_rpl/RWLOCK_transaction_observation_list" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/session/LOCK_srv_session_collection" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/session/LOCK_srv_session_collection" OP "W"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/sql/gtid_commit_rollback" OP "W"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/sql/LOCK_system_variables_hash" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/sql/LOGGER::LOCK_logger" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "rwlock/sql/Trans_delegate::lock" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/group_rpl/LOCK_group_member_info_manager_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/group_rpl/LOCK_group_member_info_update_lock"
+ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/group_rpl/LOCK_synchronized_queue"
+ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "mutex/sql/Gtid_set::gtid_executed::free_intervals_mutex"
+ARC FROM "mutex/group_rpl/LOCK_certification_members" TO "rwlock/group_rpl/RWLOCK_certifier_stable_gtid_set" OP "W"
+ARC FROM "mutex/group_rpl/LOCK_clone_handler_run" TO "mutex/innodb/log_files_mutex"
-ARC FROM "mutex/group_rpl/LOCK_clone_read_mode" TO "rwlock/sql/LOCK_system_variables_hash" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_mysql_handler_thread_run" TO "mutex/group_rpl/LOCK_synchronized_queue"
+ARC FROM "mutex/group_rpl/LOCK_mysql_thread_handler_dispatcher_run" TO "mutex/group_rpl/LOCK_synchronized_queue"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "cond/group_rpl/COND_applier_module_run"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "cond/sql/Relay_log_info::stop_cond"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "mutex/group_rpl/LOCK_applier_module_run"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "mutex/group_rpl/LOCK_applier_module_suspend"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "mutex/group_rpl/LOCK_certification_info"
+ARC FROM "mutex/group_rpl/LOCK_plugin_applier_module_initialize_terminate" TO "mutex/group_rpl/LOCK_certification_members"
... (truncated)
```
