# Patch Context: MYSQL-GH-ebaed22bbdf0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/ebaed22bbdf0625c43b3116ae52d946c929ba5e1

### Commit Message
```
[PATCH] Bug#30962261 show fields command regression on mysql 8.0

Problem1: Number of access checks done when executing a INFORMATION_SCHEMA
system view is more than neccessary. This is observed through
performance_schema.profiling table.

Solution: There are access checks done on DD tables that are used by
INFORMATION_SCHEMA system views. As these DD tables are opened under system
view and are not requested explicitly by any SQL statement by user, these
checks become unnessesary. MySQL does perform access check if a SQL
statement explicitly specifies DD table names and does reject such request.
After this patch there are 13 less access checks done, per SHOW FULL FIELDS
command. It is also observed that the patch saves few microsec's for every
SHOW FULL FIELDS command.

Problem2: The bug also reports that the SHOW FULL FIELDS takes more time on
8.0 when compared to 5.7, when mysqlslap tool is run with --concurrency=100.

Analysis: After running few more tests, it is observed that 8.0 performs
better than 5.7 when tested with higher --concurreny values on mysqlslap.
E.g., the 'time' command on mysqlslap show following 'real' user time,

  --concurrency     5.7       8.0
  ===============================
   10             3.02s     4.36s
  100             6.48s     7.79s
  200            15.16s    14.44s
  250         1m:45.19s    19.01s
  300         1m:53.93s    21.90s
  250         2m:02.62s    26.83s

The trend shows that 8.0 continues to performance better on high
concurrency levels. The tests are run on server with several processors.

Change-Id: Ib15bd287b194c0f25fa6e9a63b56479d1a8bade3
---
 sql/auth/sql_authorization.cc | 9 +++++++--
 sql/sql_view.cc               | 8 +++++---
 2 files changed, 12 insertions(+), 5 deletions(-)
```

### File: `sql/auth/sql_authorization.cc`

**Changed lines:**
```diff
-  if (all_tables->is_internal()) {
-    // Optimizer internal tables does not need any privilege checking.
+  /*
+    Optimizer internal tables and the DD tables used under the
+    INFORMATION_SCHEMA system views does not need any privilege checking.
+  */
+  if (all_tables->is_internal() ||
+      (all_tables->referencing_view &&
+       all_tables->referencing_view->is_system_view)) {
```

### File: `sql/sql_view.cc`

**Changed lines:**
```diff
-  thd->parsing_system_view = dd::get_dictionary()->is_system_view_name(
+  bool parsing_system_view = dd::get_dictionary()->is_system_view_name(
+  thd->parsing_system_view = parsing_system_view;
-    Skip this step if we are opening view for prelocking only.
+    Skip this step if we are opening view for prelocking only or if this is
+    a DD table used under INFORMATION_SCHEMA system view.
-  if (!view_ref->prelocking_placeholder) {
+  if (!view_ref->prelocking_placeholder && !parsing_system_view) {
```
