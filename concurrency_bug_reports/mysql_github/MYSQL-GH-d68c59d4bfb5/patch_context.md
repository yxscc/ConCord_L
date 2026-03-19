# Patch Context: MYSQL-GH-d68c59d4bfb5

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d68c59d4bfb5ea1a25a21f1f671413341abb3896

### Commit Message
```
[PATCH] Bug#28412285: UPDATE TSAN.SUPP

Update the Thread Sanitizer suppressions file so that bootstrap + main.1st
runs without warnings.

Also fix a data race for the server_operational_state mysqld.cc
static variable by using std::atomic.

Change-Id: I78a71c274cfb0e3f34b8b7d6eb4c492afaf3efd4
---
 mysql-test/tsan.supp | 23 +++++++++++++++--------
 sql/mysqld.cc        |  3 ++-
 2 files changed, 17 insertions(+), 9 deletions(-)
```

### File: `mysql-test/tsan.supp`

**Changed lines:**
```diff
-race:pthread_barrier
-
-race:lf_pinbox_put_pins
-race:pfs_end_statement_v1
-race:PFS_buffer_default_allocator
-race:PFS_memory_stat::full_aggregate_to
+race:PFS_buffer_default_array
+race:PFS_memory_safe_stat::count_free
+race:PFS_memory_safe_stat::count_alloc
+race:PFS_statement_stat::delayed_reset
+
+race:thread_state_info
+race:plugin_shutdown
+race:log_builtins_filter_run
+race:MY_LOCALE_ERRMSGS::destroy
+race:get_one_variable_ext
-race:Protocol_classic::get_rw_status
-race:THD::get_command
+race:ngs::Scheduler_dynamic::wait_if_idle_then_delete_worker
+race:ngs::Socket_events::break_loop
+deadlock:Persisted_variables_cache::lock
+
+signal:my_print_stacktrace
```

### File: `sql/mysqld.cc`

**Changed lines:**
```diff
-static enum_server_operational_state server_operational_state = SERVER_BOOTING;
+static std::atomic<enum_server_operational_state> server_operational_state{
+    SERVER_BOOTING};
```
