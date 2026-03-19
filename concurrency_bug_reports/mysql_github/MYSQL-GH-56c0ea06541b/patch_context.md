# Patch Context: MYSQL-GH-56c0ea06541b

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/56c0ea06541bfb6345ad93127958eb66e5c1cd89

### Commit Message
```
[PATCH] BUG#24801209: RPL_GTID.RPL_GTID_TEMP_TABLE FAILS SPORADICALLY
 ON PB2               IN DIFF_TABLES.INC

Problem
-------

The MTR test rpl_gtid.rpl_gtid_temp_table fails sporadically on
pushbuild on perpush as well as weekly/daily runs due to diff-
erence in table contents between master and slave being reported
by "include/diff_tables.inc".

Analysis
--------

The issue seems to be caused because of missing synchronization point
between master and slave after the workload and before the master/slave
diff tables check.

Fix
---

Added a master/slave synchronization before table diff checks.
---
 mysql-test/suite/rpl/r/rpl_gtid_temp_table.result | 2 ++
 mysql-test/suite/rpl/t/rpl_gtid_temp_table.test   | 4 ++++
 2 files changed, 6 insertions(+)
```

### File: `mysql-test/suite/rpl/r/rpl_gtid_temp_table.result`

**Changed lines:**
```diff
+include/sync_slave_sql_with_master.inc
+[connection master]
```

### File: `mysql-test/suite/rpl/t/rpl_gtid_temp_table.test`

**Changed lines:**
```diff
+# Sync slave with master before checking diff tables
+--source include/sync_slave_sql_with_master.inc
+--source include/rpl_connection_master.inc
+
```
