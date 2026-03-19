# Patch Context: MYSQL-GH-7dee8583cb99

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/7dee8583cb99b8dfd93838fd636088a07cfa0292

### Commit Message
```
[PATCH] Bug #22616245: TIMEOUT IN RPL SEMISYNC TESTS - COMMUNITY
 BUNDLE

SSL disabled for
  rpl.rpl_semi_sync_deadlock
  rpl.rpl_semi_sync_group_commit_deadlock
  rpl.rpl_semi_sync_non_group_commit_deadlock
---
 mysql-test/suite/rpl/t/disabled.def                            | 3 ---
 mysql-test/suite/rpl/t/rpl_semi_sync_deadlock-master.opt       | 2 +-
 .../suite/rpl/t/rpl_semi_sync_group_commit_deadlock-master.opt | 2 +-
 .../rpl/t/rpl_semi_sync_non_group_commit_deadlock-master.opt   | 2 +-
 4 files changed, 3 insertions(+), 6 deletions(-)
```

### File: `mysql-test/suite/rpl/t/disabled.def`

**Changed lines:**
```diff
-rpl_semi_sync_deadlock                  : Bug#22616245 2016-01-28 Erlend times out in the community build
-rpl_semi_sync_group_commit_deadlock     : Bug#22616245 2016-01-28 Erlend times out in the community build
-rpl_semi_sync_non_group_commit_deadlock : Bug#22616245 2016-01-28 Erlend times out in the community build
```

### File: `mysql-test/suite/rpl/t/rpl_semi_sync_deadlock-master.opt`

**Changed lines:**
```diff
-$SEMISYNC_PLUGIN_OPT
+$SEMISYNC_PLUGIN_OPT --skip-ssl
```

### File: `mysql-test/suite/rpl/t/rpl_semi_sync_group_commit_deadlock-master.opt`

**Changed lines:**
```diff
-$SEMISYNC_PLUGIN_OPT --sync_binlog=0
+$SEMISYNC_PLUGIN_OPT --sync_binlog=0 --skip-ssl
```

### File: `mysql-test/suite/rpl/t/rpl_semi_sync_non_group_commit_deadlock-master.opt`

**Changed lines:**
```diff
-$SEMISYNC_PLUGIN_OPT --sync_binlog=0
+$SEMISYNC_PLUGIN_OPT --sync_binlog=0 --skip-ssl
```
