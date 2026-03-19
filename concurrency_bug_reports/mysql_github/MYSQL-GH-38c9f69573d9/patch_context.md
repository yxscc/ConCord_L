# Patch Context: MYSQL-GH-38c9f69573d9

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/38c9f69573d966917592d5a3a7f4452ad59454c0

### Commit Message
```
[PATCH] Bug#34506092 De-couple checkpointer thread from the log files

Description
-----------
The log.periodical_checkpoints_enabled is documented as enabling
periodical checkpoints (every 1s), but in reality
log_should_checkpoint() treats true as permitting it to also make
checkpoints whenever it would help free the oldest file, which creates a
tight dependency which isn't really needed, because file governor is
already rushing the oldest consumer in case it really needs to reclaim
oldest file, and checkpointer's consumer already implements a method
to create checkpoint in new file when requested to by file governor.

This isn't a bug, but it does force checkpointer to understand the
concept of "log file", take some low level mutexes, etc. just to
figure out if it should do a periodical checkpoint, which is not
needed or expected.

Fix:
----
Remove IB_mutex_guard files_lock call and other checks in
log_should_checkpoint to figure out periodic checkpoint
i.e. periodic checkpoints should be periodic, that is, dependent on
the time elapsed, not on some files occupation status.

Change-Id: Ie38f4cca60bf641c3369025ae2040bce4ea0eb1a
---
 storage/innobase/log/log0chkp.cc | 20 ++++----------------
 1 file changed, 4 insertions(+), 16 deletions(-)
```

### File: `storage/innobase/log/log0chkp.cc`

**Changed lines:**
```diff
-          a) periodical checkpoints are enabled and either more than 1s
-             elapsed since the last checkpoint or checkpoint could be
-             written in the next redo log file,
+
+          a) periodical checkpoints are enabled and more than 1s
+             elapsed since the last checkpoint,
-  /* Below is the check if a periodical checkpoint should be written. */
-  IB_mutex_guard files_lock{&log.m_files_mutex, UT_LOCATION_HERE};
-
-  const auto checkpoint_file = log.m_files.find(last_checkpoint_lsn);
-  ut_a(checkpoint_file != log.m_files.end());
-  ut_a(!checkpoint_file->m_consumed);
-
-  const auto checkpoint_time_elapsed = log_checkpoint_time_elapsed(log);
-
-  ut_a(last_checkpoint_lsn < checkpoint_file->m_end_lsn);
-
-  return checkpoint_time_elapsed >= get_srv_log_checkpoint_every() ||
-         checkpoint_file->m_end_lsn < oldest_lsn;
+  return get_srv_log_checkpoint_every() <= log_checkpoint_time_elapsed(log);
```
