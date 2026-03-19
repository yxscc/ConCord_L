# Patch Context: MYSQL-GH-bcd08c992185

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/bcd08c992185ca74d87ae6390e20a1f83fbbfa80

### Commit Message
```
[PATCH] Bug#34930219 Missing synchronization of access to
 THD::m_protocol causing SIGSEGV

Followup fix: Moving test and result file to internal.

Change-Id: Ic9188da7aa08af6c2709219d5d3fb61f5c803913
(cherry picked from commit 9f841c44dd1b128fbd6288c2393f58db89d3e00e)
---
 .../x/r/information_schema_processlist.result | 34 ----------
 .../x/t/information_schema_processlist.test   | 67 -------------------
 2 files changed, 101 deletions(-)
 delete mode 100644 mysql-test/suite/x/r/information_schema_processlist.result
 delete mode 100644 mysql-test/suite/x/t/information_schema_processlist.test
```

### File: `mysql-test/suite/x/r/information_schema_processlist.result`

**Changed lines:**
```diff
-# I. Reproduce race condition between popping the protocol and selecting
-#    from I_S processlist (Bug#34930219):
-# 1. Create X Protocol session (X1) using "x_root" account and hang it
-#    before popping the protocol (sync point: wait_before_popping_protocol)
-# 2. Create classic protocol session(C1) and list all sessions,
-#    hang it at sync point 'wait_before_returning_protocol'.
-# 3. Wait until C1 is at the expected sync point, then wakeup X1.
-
-
-#
-# Connect X1, send signal.
-
-#
-# Connect Cl, wait for signal.
-SET DEBUG_SYNC= 'now WAIT_FOR waiting_popping';
-
-#
-# Use C1 and list all sessions, wait before returning the protocol.
-SET DEBUG_SYNC= 'wait_before_checking_alive SIGNAL waiting_checking WAIT_FOR continue_checking';
-SELECT COUNT(*) > 0 from information_schema.processlist;
-
-#
-# From the default connection, wait for threads being halted, then
-# let both clients continue.
-SET DEBUG_SYNC= 'now WAIT_FOR waiting_checking';
-SET DEBUG_SYNC= 'now SIGNAL continue_popping';
-SET DEBUG_SYNC= 'now SIGNAL continue_checking';
-
-#
-# Go back to C1 and reap.
-COUNT(*) > 0
-1
-Warnings:
-Warning	1287	'INFORMATION_SCHEMA.PROCESSLIST' is deprecated and will be removed in a future release. Please use performance_schema.processlist instead
```

### File: `mysql-test/suite/x/t/information_schema_processlist.test`

**Changed lines:**
```diff
-# This test is created to reproduce a race condition where the session is popping
-# the protocol while I_S processlist is accessing the protocol pointer.
-
-
-
-
-## Test setup.
-
-SET DEBUG_SYNC= 'wait_before_popping_protocol SIGNAL waiting_popping WAIT_FOR continue_popping';
-SELECT 1;
-EOF
-
-## Start the X client.
-
-## Connect C1
-SET DEBUG_SYNC= 'now WAIT_FOR waiting_popping';
-
-## Let C1 wait while returning the protocol.
-SET DEBUG_SYNC= 'wait_before_checking_alive SIGNAL waiting_checking WAIT_FOR continue_checking';
-send SELECT COUNT(*) > 0 from information_schema.processlist;
-
-## Both C1 and X1 are now halted. First let X1 continue, then C1.
-SET DEBUG_SYNC= 'now WAIT_FOR waiting_checking';
-SET DEBUG_SYNC= 'now SIGNAL continue_popping';
-SET DEBUG_SYNC= 'now SIGNAL continue_checking';
-
-reap;
-
-## Cleanup
```
