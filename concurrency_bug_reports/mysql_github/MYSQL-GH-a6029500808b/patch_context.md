# Patch Context: MYSQL-GH-a6029500808b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/a6029500808b59598920caa5030224f73f7bc2df

### Commit Message
```
[PATCH] BUG#53621: check_testcase fails for rpl_do_grant in
 mysql-5.1-bugteam

MTR sporadically reported that rpl_do_grant does not
clean up after itself.

We fix this by backporting BUG 50984 fix. This deploys
missing synchronization between master and slave.

Additionally, it also fixes the check_testcase for
rpl_tmp_table_and_DDL.
---
 mysql-test/suite/rpl/r/rpl_do_grant.result     | 10 +++++++---
 mysql-test/suite/rpl/t/rpl_do_grant.test       | 18 ++++++++++++++----
 .../suite/rpl/t/rpl_tmp_table_and_DDL.test     |  1 +
 3 files changed, 22 insertions(+), 7 deletions(-)
```

### File: `mysql-test/suite/rpl/r/rpl_do_grant.result`

**Changed lines:**
```diff
+call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
-call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
-USE mtr;
-call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
+stop slave;
+drop table if exists t1,t2,t3,t4,t5,t6,t7,t8,t9;
+reset master;
+reset slave;
+drop table if exists t1,t2,t3,t4,t5,t6,t7,t8,t9;
+start slave;
```

### File: `mysql-test/suite/rpl/t/rpl_do_grant.test`

**Changed lines:**
```diff
+call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
+sync_slave_with_master;
+connection master;
+-- sync_slave_with_master
+-- connection master
+
+# user was already dropped in the slave before
+# so no need to wait for the slave to replicate
+# this statement (if it did and we later synced
+# the slave it would end up in an error anyway)
-call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
-connection slave;
-USE mtr;
-call mtr.add_suppression("Slave: Operation DROP USER failed for 'create_rout_db'@'localhost' Error_code: 1396");
+# finish entire clean up (remove binlogs)
+# so that we leave a pristine environment for the
+# following tests
+-- source include/master-slave-reset.inc
```

### File: `mysql-test/suite/rpl/t/rpl_tmp_table_and_DDL.test`

**Changed lines:**
```diff
+sync_slave_with_master;
```
