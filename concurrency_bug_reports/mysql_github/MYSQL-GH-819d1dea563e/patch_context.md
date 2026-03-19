# Patch Context: MYSQL-GH-819d1dea563e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/819d1dea563e7569d55baadf7ee57ab725b17c52

### Commit Message
```
[PATCH] Bug#36425219 log_writer_write_buffer must double-check
 log.write_lsn after reacquiring mutex

The log_writer_write_buffer calls various functions which could
temporarily release log.writer_mutex, which in case of
--innodb_log_writer_threads=OFF
could lead to other threads writing to redo log in between.
In such case the value of log.write_lsn stored in a local variable would
not longer be valid.

This patch lets log_writer_write_buffer return (so that the caller can
retry) in case log.write_lsn has changed value meanwhile.

Change-Id: Ieae034d059a97927e8aaef32d2c119a1295e25c6
---
 storage/innobase/log/log0write.cc | 14 +++++++++++++-
 1 file changed, 13 insertions(+), 1 deletion(-)
```

### File: `storage/innobase/log/log0write.cc`

**Changed lines:**
```diff
-a new log file. If some data was written, the log.write_lsn is advanced.
+a new log file or if it notices that some other thread has written to the
+redo log meanwhile. If some data was written, the log.write_lsn is advanced.
+  /* We do hold the log->writer_mutex now, but log_writer_wait_on_checkpoint(),
+  log_writer_wait_on_archiver(), or log_writer_wait_on_consumers() could have
+  released it for a moment. So, in case --innodb_log_writer_threads=OFF, another
+  thread could have already performed a write to the redo log, in which case we
+  should not even try to (over)write it again. In extreme case, the log buffer
+  already contains a different range of lsns, we might have moved to another
+  file, or even removed the old one, etc. If we detect that any write has
+  happened, we let the caller retry.*/
+  if (last_write_lsn != log.write_lsn.load()) {
+    return;
+  }
```
