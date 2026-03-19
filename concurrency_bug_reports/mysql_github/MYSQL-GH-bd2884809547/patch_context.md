# Patch Context: MYSQL-GH-bd2884809547

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bd288480954739aedbf64ab5fc42ffc4192a25e1

### Commit Message
```
[PATCH] LOCK ORDER

Refresh mysql-test/lock_order_dependencies.txt with current code.

Approved by: Georgi Kodinov <georgi.kodinov@oracle.com>
---
 mysql-test/lock_order_dependencies.txt | 982 ++++++++++++++-----------
 1 file changed, 533 insertions(+), 449 deletions(-)
```

### File: `mysql-test/lock_order_dependencies.txt`

**Changed lines:**
```diff
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/innodb/lock_mutex"
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/innodb/trx_mutex"
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "mutex/sql/LOCK_plugin"
-ARC FROM "mutex/group_rpl/LOCK_applier_module_run" TO "rwlock/components/LOCK_registry" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/tina"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/csv/TINA_SHARE::mutex"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK::mutex"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/mysys/THR_LOCK_open"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_open"
-ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/LOCK_table_cache"
+ARC FROM "mutex/group_rpl/LOCK_certification_info" TO "mutex/sql/THD::LOCK_thd_sysvar"
-ARC FROM "mutex/group_rpl/LOCK_plugin_modules_termination" TO "rwlock/components/LOCK_registry" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "cond/sql/DEBUG_SYNC::cond"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/group_rpl/LOCK_delayed_init_run"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/innodb/lock_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/innodb/trx_mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/session/LOCK_srv_session_threads"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/Cost_constant_cache::LOCK_cost_const"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/DEBUG_SYNC::mutex"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_connection_count"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_global_system_variables"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_plugin"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_slave_list"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_sql_rand"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_status"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_thd_remove"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_thread_ids"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOCK_transaction_cache"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/LOG::LOCK_log"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/THD::LOCK_query_plan"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/THD::LOCK_thd_protocol"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "mutex/sql/THD::LOCK_thd_query"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "prlock/sql/MDL_lock::rwlock" OP "W"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/components/LOCK_registry" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/components/LOCK_registry" OP "W"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/session/LOCK_srv_session_collection" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/session/LOCK_srv_session_collection" OP "W"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/sql/LOCK_system_variables_hash" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/sql/LOGGER::LOCK_logger" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_plugin_running" TO "rwlock/sql/Trans_delegate::lock" OP "R"
-ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "mutex/innodb/lock_mutex"
+ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "mutex/innodb/lock_sys_page_mutex"
+ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "mutex/innodb/lock_sys_table_mutex"
-ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "mutex/innodb/srv_sys_mutex"
-ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "rwlock/sql/gtid_commit_rollback" OP "R"
+ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "sxlock/innodb/lock_sys_global_rw_lock" OP "S"
+ARC FROM "mutex/group_rpl/LOCK_recovery_donor_selection" TO "sxlock/innodb/trx_purge_latch" OP "S"
-ARC FROM "mutex/group_rpl/LOCK_stage_monitor_handler" TO "rwlock/components/LOCK_registry" OP "R"
+ARC FROM "mutex/innodb/autoinc_mutex" TO "mutex/innodb/buf_pool_zip_free_mutex"
+ARC FROM "mutex/innodb/autoinc_mutex" TO "mutex/innodb/buf_pool_zip_hash_mutex"
... (truncated)
```
