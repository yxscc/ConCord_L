# Patch Context: MYSQL-GH-315fcfdc0ba2

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/315fcfdc0ba27af45121aa9a3e013c5bbdae3d25

### Commit Message
```
[PATCH] BUG#37037967: Race conditions in tests for
 replication_applier_metrics component

* Problem

Generally, tests for the replication_applier_metrics component
introduced in WL#15620 were assuming that, just because one metric had
been updated, metrics that account for the same event were updated
too.  For example, just because the number of committed transactions
has been incremented, it assumed that also the size of committed
transactions has been incremented too. That is generally not true;
each metric is updated by a single atomic counter increment; two such
increments are not atomic together.

* Fix

Introduce new test utility assert_eventually.inc. Use this whenever
needed.

Change-Id: I71cad35496d15898c1ab87487836c1c31b8f2f8d
---
 mysql-test/include/assert.inc            |  29 +++---
 mysql-test/include/assert_eventually.inc | 116 +++++++++++++++++++++++
 2 files changed, 134 insertions(+), 11 deletions(-)
 create mode 100644 mysql-test/include/assert_eventually.inc
```

### File: `mysql-test/include/assert.inc`

**Changed lines:**
```diff
+--let $include_filename = assert.inc [$assert_text]
+--let $_assert_old_eval_expr = $eval_expr
+--let $_assert_old_eval_result = $eval_result
+--let $_assert_old_eval_no_result = $eval_no_result
+--let $_assert_old_rpl_debug = $rpl_debug
+--let $eval_expr = $assert_cond
+    # Print results of sub-statements.
+    --echo # Re-executing the condition to print intermediate results.
+    --let $rpl_debug = 1
+    --source include/eval.inc
+    --echo # End re-executing the condition to print intermediate results.
+--let $include_filename = assert.inc [$assert_text]
+--let $assert_text =
+--let $assert_cond =
+--let $rpl_debug = $_assert_old_rpl_debug
+--let $eval_expr = $_assert_old_eval_expr
+--let $eval_result = $_assert_old_eval_result
+--let $eval_no_result = $_assert_old_eval_no_result
```

### File: `mysql-test/include/assert_eventually.inc`

**Changed lines:**
```diff
+# ==== Purpose ====
+#
+# Wait until a condition holds, fail with debug info if it does not become
+# true within defined timeout period (defaulting to 5 minutes).
+#
+# The condition has the same form as expressions evaluated by include/eval.inc
+#
+# This is similar to wait_condition.inc, with the following differences:
+#
+# - This file is meant to be used to verify a test requirement, whereas
+#   wait_contion.inc is meant to be used to prepare a test scenario.
+#   So, both scripts wait for the server to reach a given state;
+#   wait_condition.inc should be used when that state is just needed to avoid
+#   a race condition in the test; assert_eventually.inc should be used when
+#   it is the purpose of the test to verify that the state is reached.
+#
+# - This file prints to the result file; wait_condition.inc does not.
+#
+# - This file uses eval.inc to evaluate compound expressions; wait_condition.inc
+#   does not.
+#
+# ==== Usage ====
+#
+# --let $assert_text = Relay_Log_Pos must be between min_pos and max_pos
+# --let $assert_cond = [SHOW REPLICA STATUS, Relay_Log_Pos, 1] >= $min_pos AND <1> <= $max_pos
+# [--let $assert_timeout = N]
+# [--let $extra_debug_info = some text]
+# [--let $extra_debug_eval = expression parsable by include/eval.inc]
+# [--let $rpl_debug = 1]
+# --source include/assert_eventually.inc
+#
+# Parameters:
+#
+# $assert_text, $assert_cond, $rpl_debug, $assert_no_stop,
+# $extra_debug_info, $extra_debug_eval
+#   See assert.inc.
+#   Note: contrary to assert.inc, this script does not have an $assert_escape
+#   parameter. This script always escapes properly.
+#
+# $assert_timeout
+#   If the condition does not hold within this number of seconds, fail the test.
+#   If this variable is not set, the timeout defaults to 5 minutes.
+
+
+--let $include_filename = assert_eventually.inc [$assert_text]
+--source include/begin_include_file.inc
+
+if ($rpl_debug)
+{
+  --echo # debug: assert_text='$assert_text' assert_cond='$assert_cond'
... (truncated)
```
