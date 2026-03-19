# Patch Context: MYSQL-GH-270d18368650

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/270d183686506b3b3a8eac8964d7ce802b18a720

### Commit Message
```
[PATCH] BUG#28072385 INNODB CRASHES FROM LONG LOCK WAIT - LOG WRITER
             WAITING FOR CHECKPOINTER

1. We missed a margin between boundary up to which log writer
may write and boundary up to which log_free_check() calls do
not have to wait (after they included the concurrency margin).
This margin has been restored and it is called "extra_margin".

2. There was a completely useless safety-margin equal to 10%
of true redo capacity. The safety margin is supposed not to
be used (never, ever). We decrease size of the margin to:
  min(10% of true redo capacity, 1024 * UNIV_PAGE_SIZE).

3. The concurrency margin became increased by 5% of redo capacity
(after the safety_margin is subtracted from the redo capacity).
Therefore the initial value of concurrency_margin is now greater
by a value which does not depend on number of concurrent threads.
This is an extra protection for two cases:
  - when innodb_thread_concurrency = 0,
  - when we miss a call to log_free_check() in some flow (bug).

4. What's more, the concurrency_margin became adaptively increased
when log_writer enters the extra_margin. If that happens, we had to
either encounter a missing call to log_free_check() or we have the
unlimited thread concurrency (innodb_thread_concurrency = 0) case.
Then next log_free_check() calls are stopped even earlier and the
log_writer thread proceeds further (it still has the extra_margin
in which it can operate (5% of redo capacity)). We hopefully will
resolve the problems (thanks to log_writer writing further, which
allows to unlock the oldest dirty pages, flush them and advance
the checkpoint) and next time we will stop users at log_free_check()
calls earlier (this point might be moved up to even 50% of redo).
When log_writer exits the extra_margin (by checkpoint advanced),
it notices the fact and next time it re-enters the extra_margin,
it increases the concurrency_margin again. Each time it increases
the concurrency_margin, it does that by 20%.

5. Do not kill MySQL e
```

### File: `mysql-test/suite/innodb/r/monitor.result`

**Changed lines:**
```diff
+log_free_space	disabled
+log_concurrency_margin	disabled
+log_writer_on_file_space_waits	disabled
+log_writer_on_archiver_waits	disabled
```

### File: `mysql-test/suite/sys_vars/r/innodb_monitor_disable_basic.result`

**Changed lines:**
```diff
+log_free_space	disabled
+log_concurrency_margin	disabled
+log_writer_on_file_space_waits	disabled
+log_writer_on_archiver_waits	disabled
```

### File: `mysql-test/suite/sys_vars/r/innodb_monitor_enable_basic.result`

**Changed lines:**
```diff
+log_free_space	disabled
+log_concurrency_margin	disabled
+log_writer_on_file_space_waits	disabled
+log_writer_on_archiver_waits	disabled
```

### File: `mysql-test/suite/sys_vars/r/innodb_monitor_reset_all_basic.result`

**Changed lines:**
```diff
+log_free_space	disabled
+log_concurrency_margin	disabled
+log_writer_on_file_space_waits	disabled
+log_writer_on_archiver_waits	disabled
```

### File: `mysql-test/suite/sys_vars/r/innodb_monitor_reset_basic.result`

**Changed lines:**
```diff
+log_free_space	disabled
+log_concurrency_margin	disabled
+log_writer_on_file_space_waits	disabled
+log_writer_on_archiver_waits	disabled
```

### File: `storage/innobase/arch/arch0log.cc`

**Changed lines:**
```diff
+/** Force to abort the archiver (state becomes ARCH_STATE_ABORT). */
+void Arch_Log_Sys::force_abort() {
+  lsn_t lsn_max = LSN_MAX; /* unused */
+  uint to_archive = 0;     /* unused */
+  check_set_state(true, &lsn_max, &to_archive);
+}
+
-      need_to_abort = is_abort || (is_shutdown && *to_archive == 0);
-
+      /* We could abort archiver from log_writer when
+      it is already in the aborted state (shutdown). */
+      break;
```

### File: `storage/innobase/buf/buf0flu.cc`

**Changed lines:**
```diff
+  const lsn_t redo_capacity = log_sys->lsn_capacity_for_writer;
+
-  lsn_t af_lwm = (srv_adaptive_flushing_lwm * log_get_capacity()) / 100;
+  lsn_t af_lwm = (srv_adaptive_flushing_lwm * redo_capacity) / 100;
```

### File: `storage/innobase/include/arch0arch.h`

**Changed lines:**
```diff
+  /** Force to abort the archiver (state becomes ARCH_STATE_ABORT). */
+  void force_abort();
+
```

### File: `storage/innobase/include/log0log.h`

**Changed lines:**
```diff
-/** Gets capacity of log files excluding headers of the log files.
-@return capacity for bytes addressed by lsn (including headers and footers
-of log blocks, excluding headers of log files) */
-inline lsn_t log_get_capacity();
-
-@param[in]     end_sn  inclusive end of the range of sn values */
+@param[in]     end_sn  end of the range of sn values */
-/** Waits until there is free space in the log files. The free space has to be
-available for range of sn values ending at the provided sn.
-@see @ref sect_redo_log_reclaim_space
-@param[in]	log	redo log
-@param[in]	end_sn	inclusive end of the range of sn values */
-void log_wait_for_space_in_log_file(log_t &log, sn_t end_sn);
-
-@param[in]	log	redo log
-@param[in]	end_sn	inclusive end of the range of sn values */
+@param[in]	log       redo log
+@param[in]	end_sn    end of the range of sn values */
+/** Waits until there is free space in log files which includes
+concurrency margin required for all threads. You should rather
+use log_free_check().
+@see @ref sect_redo_log_reclaim_space
+@param[in]	log   redo log
+@param[in]	sn    sn for which there should be concurrency margin */
+void log_free_check_wait(log_t &log, sn_t sn);
+
-/** Calculates required size of margin in the log files, based on
-thread concurrency limitations. Constant extra safety margin, not
-related to concurrency, is also added.
-@param[in]	log			redo log
-@param[in]	thread_concurrency	thread concurrency
-@return the required size of margin */
-uint64_t log_calc_safe_concurrency_margin(const log_t &log,
-                                          int thread_concurrency);
-
-/** Calculates required size of margin in the log files, based on
-thread concurrency limitations. Constant extra safety margin, not
-related to concurrency, is also added. The calculated margin is
-truncated to at most half of the available space in log files.
-@param[in]	log			redo log
-@param[in]	thread_concurrency	thread concurrency
-@param[out]	concurrency_margin	calculated and truncated margin
-@retval true	margin was NOT truncated (there was space in log files)
-@retval false	margin was truncated (log files had not enough space) */
-bool log_calc_concurrency_margin(const log_t &log, int thread_concurrency,
-                                 uint64_t &concurrency_margin);
+/** Increase concurrency_margin used inside log_free_check() calls. */
+void log_increase_concurrency_margin(log_t &log);
```

### File: `storage/innobase/include/log0log.ic`

**Changed lines:**
```diff
-inline lsn_t log_get_capacity() { return (log_sys->lsn_capacity); }
-
-  sn_t sn = log.sn.load();
+  const sn_t sn = log.sn.load();
-    sn += log.concurrency_safe_free_margin;
-
-    sn += log.dict_persist_margin.load();
+    /* We need to wait, because the concurrency margin could be violated
+    if we let all threads to go forward after making this check now.
-    /* We need to wait until at least concurrency_safe_free_margin
-    bytes are free in the log file. If we proceeded without waiting
-    it could happen, that we would x-lock very old dirty page in a
-    mtr, making it impossible to reclaim the free space then. */
+    The waiting procedure is rather unlikely to happen for proper my.cnf.
+    Therefore we extracted the code to seperate function, to make the
+    inlined log_free_check() small. */
-    log_wait_for_space_in_log_file(log, sn);
+    log_free_check_wait(log, sn);
```

### File: `storage/innobase/include/log0types.h`

**Changed lines:**
```diff
-  /** Margin used in calculation of @see sn_limit_for_start.
-  Protected by: writer_mutex. */
-  sn_t concurrency_safe_free_margin;
+  /** Margin used in calculation of @see sn_limit_for_start. */
+  atomic_sn_t concurrency_margin;
+  /** Capacity of redo log files for log writer thread. The log writer
+  does not to exceed this value. If space is not reclaimed after 1 sec
+  wait, it writes only as much as can fit the free space or crashes if
+  there is no free space at all (checkpoint did not advance for 1 sec). */
+  lsn_t lsn_capacity_for_writer;
+
+  /** When this margin is being used, the log writer decides to increase
+  the concurrency_margin to stop new incoming mini transactions earlier,
+  on bigger margin. This is used to provide adaptive concurrency margin
+  calculation, which we need because we might have unlimited thread
+  concurrency setting or we could miss some log_free_check() calls.
+  It is just best effort to help getting out of the troubles. */
+  lsn_t extra_margin;
+
+  /** True if we haven't increased the concurrency_margin since we entered
+  (lsn_capacity_for_margin_inc..lsn_capacity_for_writer] range. This allows
+  to increase the margin only once per issue and wait until the issue becomes
+  resolved, still having an option to increase margin even more, if new issue
+  comes later. */
+  bool concurrency_margin_ok;
+
+  /** Maximum allowed concurrency_margin. We never set higher, even when we
+  increase the concurrency_margin in the adaptive solution. */
+  lsn_t max_concurrency_margin;
+
-  /** Capacity of the log files in total, expressed in number of
-  data bytes, that is excluding bytes for headers and footers of
-  log blocks. */
-  lsn_t sn_capacity;
+  /** Capacity of the log files available for log_free_check(). */
+  lsn_t lsn_capacity_for_free_check;
-  because it is possible we will then overwrite log and spoil
-  crash recovery. */
-  lsn_t lsn_capacity;
+  because in such case we have already overwritten redo log. */
+  lsn_t lsn_real_capacity;
-  /** When checkpoint age exceeds this value, user thread needs
-  to wait. The check is performed when a new query step is started. */
-  lsn_t max_checkpoint_age;
-
```

### File: `storage/innobase/include/srv0mon.h`

**Changed lines:**
```diff
+  MONITOR_LOG_FREE_SPACE,
+  MONITOR_LOG_CONCURRENCY_MARGIN,
+  MONITOR_LOG_WRITER_ON_FREE_SPACE_WAITS,
+  MONITOR_LOG_WRITER_ON_ARCHIVER_WAITS,
```

### File: `storage/innobase/log/log0buf.cc`

**Changed lines:**
```diff
-void log_wait_for_space_in_log_file(log_t &log, sn_t end_sn) {
-  auto stop_condition = [&log, end_sn](bool) {
+void log_free_check_wait(log_t &log, sn_t sn) {
+  auto stop_condition = [&log, sn](bool) {
-    const sn_t chkp_sn =
-        log_translate_lsn_to_sn(log.last_checkpoint_lsn.load());
+    sn_t margins = log.concurrency_margin.load();
-    return (end_sn <= chkp_sn + log.sn_capacity);
+    margins += log.dict_persist_margin.load();
+
+    const lsn_t start_lsn = log_translate_sn_to_lsn(sn + margins);
+
+    const lsn_t checkpoint_lsn = log.last_checkpoint_lsn.load();
+
+    return start_lsn <= checkpoint_lsn + log.lsn_capacity_for_free_check;
```

### File: `storage/innobase/log/log0chkp.cc`

**Changed lines:**
```diff
-uint64_t log_calc_safe_concurrency_margin(const log_t &log,
-                                          int thread_concurrency) {
+static bool log_calc_concurrency_margin(log_t &log) {
-  it checks, if it should wait for the checkpoint (log_free_check()) */
+  it checks, if it should wait for the checkpoint (log_free_check()). */
-  concurrency_margin *= 10 + thread_concurrency;
+  concurrency_margin *= 10 + srv_thread_concurrency;
-  /* Add extra safety */
+  /* Add constant extra safety */
-  return (concurrency_margin);
-}
-
-bool log_calc_concurrency_margin(const log_t &log, int thread_concurrency,
-                                 uint64_t &concurrency_margin) {
-  ut_ad(log_writer_mutex_own(log));
-
-  concurrency_margin =
-      log_calc_safe_concurrency_margin(log, thread_concurrency);
+  /* Add extra safety calculated from redo-size. It is 5% of 90%
+  of the real capacity (lsn_capacity is 90% of the real capacity). */
+  concurrency_margin += ut_uint64_align_down(
+      static_cast<uint64_t>(0.05 * log.lsn_capacity_for_writer),
+      OS_FILE_LOG_BLOCK_SIZE);
-  if (concurrency_margin > log.lsn_capacity / 2) {
-    concurrency_margin = log.lsn_capacity / 2;
-
-    concurrency_margin =
-        ut_uint64_align_up(concurrency_margin, OS_FILE_LOG_BLOCK_SIZE);
-
-    return (false);
+  bool success;
+  if (concurrency_margin > log.max_concurrency_margin) {
+    concurrency_margin = log.max_concurrency_margin;
+    success = false;
+  } else {
+    success = true;
-  return (true);
+  MONITOR_SET(MONITOR_LOG_CONCURRENCY_MARGIN, concurrency_margin);
+  log.concurrency_margin.store(concurrency_margin);
+  return success;
-  const uint32_t extra_free = 2 * OS_FILE_LOG_BLOCK_SIZE;
-
-  const lsn_t chkp_lsn = log.last_checkpoint_lsn.load();
-
-  const sn_t sn_capacity = log.sn_capacity;
-
-  const sn_t sn_file_limit =
-      log_translate_lsn_to_sn(chkp_lsn) + sn_capacity - extra_free;
+  const sn_t sn_file_limit = log_translate_lsn_to_sn(
+      log.last_checkpoint_lsn.load() + log.lsn_capacity_for_free_check);
... (truncated)
```

### File: `storage/innobase/log/log0write.cc`

**Changed lines:**
```diff
-@param[in]	log		redo log
-@param[in]	buffer		the beginning of first log block to write
-@param[in]	buffer_size	number of bytes to write since 'buffer'
-@param[in]	start_lsn	lsn corresponding to first block start */
+@param[in]  log            redo log
+@param[in]  buffer         the beginning of first log block to write
+@param[in]  buffer_size    number of bytes to write since 'buffer'
+@param[in]  start_lsn	lsn  corresponding to first block start */
+/* Waits until there is free space in log files for log_writer to proceed.
+@param[in]  log             redo log
+@param[in]  last_write_lsn  previous log.write_lsn
+@param[in]  next_write_lsn  next log.write_lsn
+@return lsn up to which possible write is limited */
+static lsn_t log_writer_wait_on_checkpoint(log_t &log, lsn_t last_write_lsn,
+                                           lsn_t next_write_lsn);
+
+/* Waits until the archiver has archived enough for log_writer to proceed
+or until the archiver becomes aborted.
+@param[in]  log             redo log
+@param[in]  last_write_lsn  previous log.write_lsn
+@param[in]  next_write_lsn  next log.write_lsn */
+static void log_writer_wait_on_archiver(log_t &log, lsn_t last_write_lsn,
+                                        lsn_t next_write_lsn);
+
-@param[in]	log		redo log
-@param[in]	next_write_lsn	write up to this lsn value */
+@param[in]  log             redo log
+@param[in]  next_write_lsn  write up to this lsn value */
-@param[in,out]	log	redo log */
+@param[in,out]	log   redo log */
-@param[in,out]	buf	log file header
-@param[in]	key	encryption key
-@param[in]	iv	encryption iv
-@param[in]	is_boot	if it's for bootstrap */
+@param[in,out]  buf       log file header
+@param[in]      key       encryption key
+@param[in]      iv        encryption iv
+@param[in]      is_boot   if it's for bootstrap */
-  log.n_log_ios++;
-
-  update_current_write_ahead(log, real_offset, write_size);
-}
-
-static void log_writer_write_buffer(log_t &log, lsn_t next_write_lsn) {
-  ut_ad(log_writer_mutex_own(log));
-
-  LOG_SYNC_POINT("log_writer_write_begin");
-
-  const lsn_t last_write_lsn = log.write_lsn.load();
-
... (truncated)
```

### File: `storage/innobase/srv/srv0mon.cc`

**Changed lines:**
```diff
+    {"log_free_space", "log", "Free space in redo (emergency when negative).",
+     MONITOR_NONE, MONITOR_DEFAULT_START, MONITOR_LOG_FREE_SPACE},
+
+    {"log_concurrency_margin", "log",
+     "Current concurrency margin used (may increase).", MONITOR_NONE,
+     MONITOR_DEFAULT_START, MONITOR_LOG_CONCURRENCY_MARGIN},
+
+    {"log_writer_on_file_space_waits", "log",
+     "Waits on free space in log writer", MONITOR_NONE, MONITOR_DEFAULT_START,
+     MONITOR_LOG_WRITER_ON_FREE_SPACE_WAITS},
+
+    {"log_writer_on_archiver_waits", "log",
+     "Waits on redo archiver in log writer", MONITOR_NONE,
+     MONITOR_DEFAULT_START, MONITOR_LOG_WRITER_ON_ARCHIVER_WAITS},
+
```
