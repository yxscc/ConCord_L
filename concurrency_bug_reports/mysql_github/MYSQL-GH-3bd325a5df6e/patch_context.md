# Patch Context: MYSQL-GH-3bd325a5df6e

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/3bd325a5df6e4f828830c0380a859d9586676686

### Commit Message
```
[PATCH] Bug#36072163 innodb.doublewrite test has race condition
 between perl and restart Bug#36072349 innodb_autoextend_dml_1 and
 innodb_autoextend_dml_2 use expect file in wrong way

Added sanity checks to:
* mysql-test/include/check-testcase.test
  (which is a script executed before and after each test case)
  that there is no $MYSQLTEST_VARDIR/tmp/mysqld.$_server_id.expect file,
  as that would indicate that somebody expect the server to be shutdown
  at the beginning or the end of the test. This check is not done on
  Windows on which unlink($expect_file) done by the mysql-test-run.pl
  itself observes Permission Denied for several minutes, forcing us to
  give up to not timeout the whole test suite.
* mysql-test/include/start_mysqld.inc
  (which is a script used to start up a server after it was shutdown/crashed)
  that there is an $MYSQLTEST_VARDIR/tmp/mysqld.$_server_id.expect file,
  and that it contains "wait", because if it doesn't exist it means the test
  wasn't expecting the server to be shutdown, and if it contains "restart.*"
  instead of "wait" then it means the author of the test wanted the server to
  be automatically restarted for them (so calling start_mysqld.inc would be a race).

Fixed following issues with our tests, as the result of investigation:

* Removed binlog.binlog_crash_safe_master_checksum_myisam test, which
  contained a snippet of code extracted from another test which involved
  MyISAM and crash_commit_after_prepare fault injection - taken out of
  this context, this small snippet makes no sense, and can't cause the
  crash
* The comment in binlog_gtid.binlog_flush_logs_error claimed that the
  test uses crash_commit_before to cause a crash, but actually it always
  used simulate_flush_commit_error which doesn't cause a crash but an
  error
* The innodb.alter_crash tried to manually write "restart" to expect
  file, then called start_mysql.inc, too, which caused a race. Changed
  that to use expect_crash.inc instead.
* Same in i
```

### File: `mysql-test/include/check-testcase.test`

**Changed lines:**
```diff
+--let $_server_id = `SELECT @@server_id`
+# There should be no expect file before nor after the test, because
+# existence of this file means author expects the server to be off,
+# while it is an assumption that the server is up and running at
+# the start and end of the test (in particular this script queries it).
+# Unfortunately, we can't verify this on Windows, because there the
+# unlink($expect_file) sometimes fails due to Permission Denied
+# despite numerous retries. In such case the test runner leaves the
+# file around, in hope it will be cleaned up later or not cause too
+# much trouble to the next test case. The trade-off here is that if
+# we insist on checking this on Windows, it will fail a lot without
+# revealing any real problem in how the test script is written, and
+# inceasing number of retries makes whole test suite time out, as this
+# happens quite frequently during whole test suite. Verifying on Linux
+# is enough to catch bugs in how the test scenario is writen.
+--source include/check_windows.inc
+if (!$have_windows)
+{
+  --list_files $MYSQLTEST_VARDIR/tmp mysqld.$_server_id.expect
+}
-if (`SELECT @@server_id <> 0`) {
+if ($_server_id) {
```

### File: `mysql-test/include/check_windows.inc`

**Changed lines:**
```diff
+--let $have_windows = `SELECT CONVERT(@@version_compile_os using latin1) IN ('Win32', 'Win64', 'Windows')`
```

### File: `mysql-test/include/mtr_check.sql`

**Changed lines:**
```diff
-    WHERE COMMAND NOT IN ('Sleep', 'Daemon')
+    WHERE COMMAND NOT IN ('Sleep', 'Daemon', 'Killed')
```

### File: `mysql-test/include/not_asan_windows.inc`

**Changed lines:**
```diff
-let $have_asan_windows = `SELECT VERSION() LIKE '%asan%' AND CONVERT(@@version_compile_os using latin1) IN ("Win32", "Win64", "Windows")`;
+let $have_asan_windows = `SELECT VERSION() LIKE '%asan%' AND CONVERT(@@version_compile_os using latin1) IN ('Win32', 'Win64', 'Windows')`;
```

### File: `mysql-test/include/start_mysqld.inc`

**Changed lines:**
```diff
+# A common bug in our tests was that people tried to call start_mysqld.inc
+# while the expect file already existed and contained something other than "wait",
+# i.e "restart", "restart_abort" etc.
+# This was a race condition between server being restarted due to the inclusion
+# of this script, and restart because the test runner notices something other
+# than "wait".
+# The proper way of using start_mysqld.inc is to call it when you know the
+# server is not running - this is tricky, so as a compromise you should at
+# least ensure you are not connected. How? You've used a script which waits
+# for the server to shut down or at least disconnect your connection, or
+# you've executed a query which triggered a fatal error and your client
+# got disconnected (--error CR_SERVER_LOST, 2013).
+# And you don't want the test runner to ressurect the server, so the expect
+# file should exists and contain "wait" in it.
+# If it doesn't exist, then the test runner will panic, that server went
+# away and you didn't expect it. If it exists and has "restart" or
+# "restart_abort" in it, then the test runner will restart the server for
+# you, so you shouldn't attempt to also start it in parallel by using this
+# script.
+# Another, more rare bug was to try to use start_mysqld.inc when the expect
+# file doesn't even exit. This implies that the server is up and running, too,
+# as otherwise the test runner would panic not seeing the expect file.
+# Trying to start the server while it is already started indicates a logic bug.
+# Thus, we assert that the expect file exists and contains "wait" in it.
+
+--let $_sm_old_wait_timeout=$wait_timeout
+--let $wait_timeout=0
+--source include/wait_for_wait_in_expect_file.inc
+--let $wait_timeout=$_sm_old_wait_timeout
+
```

### File: `mysql-test/include/wait_for_wait_in_expect_file.inc`

### File: `mysql-test/include/wait_until_connected_again.inc`

**Changed lines:**
```diff
+--let $counter= 6000
```

### File: `mysql-test/include/windows.inc`

**Changed lines:**
```diff
-if (`select convert(@@version_compile_os using latin1) IN ("Win32","Win64","Windows") = 0`)
+--source include/check_windows.inc
+if (!$have_windows)
```

### File: `mysql-test/mysql-test-run.pl`

**Changed lines:**
```diff
-        # Attempt to remove the .expect file. If it fails in
-        # windows, retry removal after a sleep.
-        my $retry = 1;
-        while (
-          unlink($expect_file) == 0 &&
-          $! == 13 &&    # Error = 13, Permission denied
-          IS_WINDOWS && $retry-- >= 0
-          ) {
-          # Permission denied to unlink.
-          # Race condition seen on windows. Wait and retry.
-          mtr_milli_sleep(1000);
+        # Attempt to remove the .expect file. It was observed that on Windows
+        # 439 are sometimes not enough, while 440th attempt succeeded. The exact
+        # cause of the problem is unknown, as trying to list the processes with
+        # open handle using sysinternal tool named Handle, caused the tool
+        # itself to crash. We make only 30 iterations here, as a trade-off,
+        # which seems to be enough in most cases, but waitng longer seems to
+        # risk timing out the whole test suite. Not removing a file might impact
+        # the next test case, thus we emit a warning in such case.
+        my $attempts = 0;
+        while (unlink($expect_file) == 0) {
+          if ($! == 13 && IS_WINDOWS && ++$attempts < 30){
+            # Permission denied to unlink.
+            # Race condition seen on windows. Wait and retry.
+            mtr_milli_sleep(1000);
+          } else {
+            mtr_warning("attempt#$attempts to unlink($expect_file) failed: $!");
+            last;
+          }
```

### File: `mysql-test/r/dd_upgrade_error_cs.result`

**Changed lines:**
```diff
-# Restart the server with default options.
-# restart
```

### File: `mysql-test/r/persisted_variables_bugs.result`

**Changed lines:**
```diff
-include/assert_grep.inc [Server should fail to start as mysqld-auto.cnf file is with wrong JSON format.]
+include/assert_grep.inc [Server should fail to start as mysqld-auto.cnf file is with wrong JSON format.]
```

### File: `mysql-test/suite/binlog/r/binlog_crash_safe_master_checksum_myisam.result`

**Changed lines:**
```diff
-call mtr.add_suppression("Attempting backtrace");
-call mtr.add_suppression("allocated tablespace *., old maximum was 0");
-call mtr.add_suppression("Error in Log_event::read_log_event()");
-call mtr.add_suppression("Buffered warning: Performance schema disabled");
-RESET MASTER;
-CREATE TABLE t2(a LONGBLOB) ENGINE=MYISAM;
-# Test case5: Inject wrong value of crc for a log event, and
-#             then set DBUG POINT to casue the master crash.
-INSERT INTO t2 (a) VALUES (REPEAT('a',1));
-# Test the transaction with a log event injected a wrong crc value
-# will be trimmed from the crashed binlog file
-include/show_binlog_events.inc
-Log_name	Pos	Event_type	Server_id	End_log_pos	Info
-binlog.000001	#	Query	#	#	BEGIN
-binlog.000001	#	Table_map	#	#	table_id: # (test.t2)
-binlog.000001	#	Write_rows	#	#	table_id: # flags: STMT_END_F
-binlog.000001	#	Query	#	#	COMMIT
-DROP TABLE t2;
```

### File: `mysql-test/suite/binlog/r/binlog_xa_recovery_errors.result`

**Changed lines:**
```diff
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
... (truncated)
```

### File: `mysql-test/suite/binlog/t/binlog_crash_safe_master_checksum_myisam-master.opt`

### File: `mysql-test/suite/binlog/t/binlog_crash_safe_master_checksum_myisam.test`

**Changed lines:**
```diff
-# ==== Purpose ====
-#
-# Verify that a transaction with wrong checksum is trimmed off from
-# the binary log when the server restarts and executes recovery.  Such
-# recovery is executed if the server restarts after a crash.
-#
-# ==== Method ====
-#
-# 1. Inject a wrong checksum using debug code.
-# 2. Crash server using debug_sync
-# 3. Restart server
-# 4. Show contents of binary log.
-#
-# ==== References ====
-#
-# WL#5493 Binlog crash-safe when master crashed
-# WL#5440 Test binlog and replication when master crashed
-
-# Don't test this under valgrind, memory leaks will occur
-
-call mtr.add_suppression("Attempting backtrace");
-call mtr.add_suppression("allocated tablespace *., old maximum was 0");
-call mtr.add_suppression("Error in Log_event::read_log_event()");
-call mtr.add_suppression("Buffered warning: Performance schema disabled");
-
-RESET MASTER;
-
-CREATE TABLE t2(a LONGBLOB) ENGINE=MYISAM;
-
-# Write file to make mysql-test-run.pl expect crash and restart
-INSERT INTO t2 (a) VALUES (REPEAT('a',1));
-
-
-DROP TABLE t2;
-
```

### File: `mysql-test/suite/binlog_gtid/r/binlog_gtid_binlog_recovery_errors.result`

**Changed lines:**
```diff
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
-include/wait_for_wait_in_expect_file.inc
```

### File: `mysql-test/suite/binlog_gtid/t/binlog_flush_logs_error.test`

**Changed lines:**
```diff
-# We will activate the debug point "crash_commit_before" this will ensure
+# We will activate the debug point "simulate_flush_commit_error" this will ensure
```

### File: `mysql-test/suite/encryption/t/upgrade.test`

**Changed lines:**
```diff
+--source include/restart_mysqld.inc
```

### File: `mysql-test/suite/innodb/include/corrupt_page.inc`

**Changed lines:**
```diff
+
+# Wait for the server to be fully closed. Otherwise we could try to open
+# a file that is still used leading to an error on Windows. It should be
+# caller's responsibility to do that, but all current usages allow to have it
+# just once, here.
+--source include/wait_until_disconnected.inc
+
-my $file = $ENV{'IBD_FILE'} or die;
-my $page_size = $ENV{'INNODB_PAGE_SIZE'} or die;
-my $page_num = $ENV{'PAGE_NUM'} or die;
+my $file        = $ENV{'IBD_FILE'}         or die "IBD_FILE is required";
+my $page_size   = $ENV{'INNODB_PAGE_SIZE'} or die "INNODB_PAGE_SIZE is required";
+my $page_num    = $ENV{'PAGE_NUM'}         or die "PAGE_NUM is required";
-open(FILE, "+<", $file) or die;
+
+# On Windows something prevents opening files for up to several minutes
+# (perhaps an antivirus). At any rate, even the mysqld process might
+# still be going through termination logic while keeping files open.
+my $attempts = 0;
+while (!open(FILE, "+<", $file)) {
+ if($! == 13 && ++$attempts < 600){
+  sleep 1;
+ }else{
+  die "Could not open the $file due to error $!"
+ }
+}
+
```

### File: `mysql-test/suite/innodb/r/session_temp_tablespaces.result`

**Changed lines:**
```diff
-# restart: --innodb_temp_tablespaces_dir=.
```

### File: `mysql-test/suite/innodb/r/zlob_rollback_crash_2.result`

**Changed lines:**
```diff
-# restart
```

### File: `mysql-test/suite/innodb/t/alter_crash.test`

**Changed lines:**
```diff
-# These are from include/shutdown_mysqld.inc and allow to call start_mysqld.inc
-
-# Write file to make mysql-test-run.pl expect crash
+--source include/expect_crash.inc
+--error CR_SERVER_LOST
-# Write file to make mysql-test-run.pl expect crash
+--source include/expect_crash.inc
+--error CR_SERVER_LOST
-# Write file to make mysql-test-run.pl expect crash
+--source include/expect_crash.inc
+--error CR_SERVER_LOST
```

### File: `mysql-test/suite/innodb/t/doublewrite.test`

**Changed lines:**
```diff
+--source include/expect_crash.inc
-perl;
-use IO::Handle;
-my $fname= "$ENV{'MYSQLD_DATADIR'}test/t1.ibd";
-open(FILE, "+<", $fname) or die;
-FILE->autoflush(1);
-binmode FILE;
-print FILE chr(0) x ($ENV{'INNODB_PAGE_SIZE'});
-close FILE;
-EOF
+--let IBD_FILE=$MYSQLD_DATADIR/test/t1.ibd
+--let PAGE_NUM="0"
+--let ALL_ZEROES=1
+--source ../include/corrupt_page.inc
+--source include/expect_crash.inc
-perl;
-use IO::Handle;
-my $fname= "$ENV{'MYSQLD_DATADIR'}test/t1.ibd";
-open(FILE, "+<", $fname) or die;
-FILE->autoflush(1);
-binmode FILE;
-print FILE chr(0) x ($ENV{'INNODB_PAGE_SIZE'}/2);
-close FILE;
-EOF
+--let IBD_FILE=$MYSQLD_DATADIR/test/t1.ibd
+--let PAGE_NUM="0"
+--let ALL_ZEROES=0
+--source ../include/corrupt_page.inc
+--source include/expect_crash.inc
-perl;
-use IO::Handle;
-my $fname= "$ENV{'MYSQLD_DATADIR'}test/t1.ibd";
-open(FILE, "+<", $fname) or die;
-FILE->autoflush(1);
-binmode FILE;
-seek(FILE, $ENV{'INNODB_PAGE_SIZE'}, SEEK_SET);
-print FILE chr(0) x ($ENV{'INNODB_PAGE_SIZE'});
-close FILE;
-EOF
+--let IBD_FILE=$MYSQLD_DATADIR/test/t1.ibd
+--let PAGE_NUM=1
+--let ALL_ZEROES=1
+--source ../include/corrupt_page.inc
+--source include/expect_crash.inc
-perl;
-use IO::Handle;
-my $fname= "$ENV{'MYSQLD_DATADIR'}test/t1.ibd";
-open(FILE, "+<", $fname) or die;
-FILE->autoflush(1);
-binmode FILE;
... (truncated)
```

### File: `mysql-test/suite/innodb/t/innodb_autoextend_dml_1.test`

**Changed lines:**
```diff
-# Write file to make mysql-test-run.pl expect crash
+--source include/expect_crash.inc
```

### File: `mysql-test/suite/innodb/t/innodb_autoextend_dml_2.test`

**Changed lines:**
```diff
-# Write file to make mysql-test-run.pl expect crash
+--source include/expect_crash.inc
```

### File: `mysql-test/suite/innodb/t/log_file_system.test`

**Changed lines:**
```diff
-let NEW_CNF_VARS = $MYSQLTEST_VARDIR/tmp/config.txt;
-open(FILE, ">$ENV{NEW_CNF_VARS}") || die "cannot open $ENV{NEW_CNF_VARS}";
-print FILE "let NEW_CMD= $cmd;\n";
-close(FILE);
-
-
```

### File: `mysql-test/suite/innodb/t/portability_tablespace_linux.test`

**Changed lines:**
```diff
+--let $wait_counter= 8000
```

### File: `mysql-test/suite/innodb/t/session_temp_tablespaces.test`

### File: `mysql-test/suite/innodb/t/zlob_rollback_crash_2.test`

**Changed lines:**
```diff
-
+# Historical note: since inception, above string seems too short to trigger the code path which could cause an error even for innodb_page_size=4k.
-
```

### File: `mysql-test/suite/innodb_fts/t/sync.test`

**Changed lines:**
```diff
+--source include/expect_crash.inc
```

### File: `mysql-test/t/dd_upgrade_error.test`

### File: `mysql-test/t/dd_upgrade_error_cs.test`

**Changed lines:**
```diff
-
-
```

### File: `mysql-test/t/persisted_variables_bugs.test`

**Changed lines:**
```diff
+--source include/shutdown_mysqld.inc
+
+--remove_file $MYSQLD_DATADIR/mysqld-auto.cnf
+
+--echo # start server with all defaults
+--source include/start_mysqld.inc
+
```

### File: `mysql-test/t/restart_server_win.test`

**Changed lines:**
```diff
-
+--disable_reconnect
+--source include/wait_until_disconnected.inc
+--disable_reconnect
+--exec echo "restart" > $MYSQLTEST_VARDIR/tmp/mysqld.1.expect
-
```
