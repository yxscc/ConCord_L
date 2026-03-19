# MYSQL-GH-3bd325a5df6e - MySQL GitHub Commit

## Title
Bug#36072163 innodb.doublewrite test has race condition between perl and restart

- **SHA**: `3bd325a5df6e4f828830c0380a859d9586676686`
- **Author**: Jakub Lopuszanski
- **Date**: 2024-03-18T18:45:35.000+01:00
- **Bug ID**: 36072163
- **Search Query**: data race

## Commit Message
```
Bug#36072163 innodb.doublewrite test has race condition between perl and restart
Bug#36072349 innodb_autoextend_dml_1 and innodb_autoextend_dml_2 use expect file in wrong way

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
* Same in innodb.doublewrite
* Same in innodb_fts.sync
* The innodb.session_temp_tablespaces thought it is starting the
  server, but actually it was already up and running already. Also,
  it looks like the intent could have been to restart with a different
  value of innodb_temp_tablespaces_dir, ".", but the reality is that
  InnoDB would still silently re-interpret it as ./#innodb_temp, so
  there's no real change from the default. I've simply removed the
  spurious call to start_mysqld.inc as it was doing nothing.
* The innodb.zlob_rollback_crash_2 was never causing a crash, (and thus
  --error had 0 on the list of possible errors), because the crashpoint
  was unreachable due to mutually contradicting conditions. Later
  developement of BLOBs code made the code even "more unreachable" because
  it introduced optimization for short blobs. For more details see
  http://RB/rb/r/23299/#header-reply115008
* The main.dd_upgrade_error_cs was trying to start the server at the
  end, because it wrongly assumme
```

## References
- GitHub: https://github.com/mysql/mysql-server/commit/3bd325a5df6e4f828830c0380a859d9586676686
- MySQL Bug: https://bugs.mysql.com/bug.php?id=36072163