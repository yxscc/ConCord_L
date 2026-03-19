# Patch Context: MYSQL-GH-c7daa4c22d9a

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c7daa4c22d9a88638d3a03592c9bfcf1d8c05ac1

### Commit Message
```
[PATCH] Bug#37843248 - router.inherit_options toggles at PB2

Description
===========
The tests uses 'wait_object.inc' script which shouln't
be used for test/router synchronization.

Fix
===
Call to 'wait_object.inc' was replaced with
`wait_mrs_read_metadata.inc`.

Change-Id: Ia84f883a1260731a7ae7f411d5e0cf338aaeeda5
---
 .../suite/router/r/inherit_options.result     | 36 ++++++-------
 .../suite/router/t/inherit_options.test       | 53 ++++++++-----------
 2 files changed, 40 insertions(+), 49 deletions(-)
```

### File: `mysql-test/suite/router/r/inherit_options.result`

**Changed lines:**
```diff
-no links
+# no links
-no links
+# no links
-with links
+# with links
-with links
+# with links schema-true
-with links
+# with links schema-true
-with links
+# with links object-false
-500 with error
+# 500 with error
-500 with error
+# 500 with error
-no error
+# no error
-500 with error
+# 500 with error
-500 with error
+# 500 with error
-with no error
+# with no error
-500 with no error
+# 500 with no error
-500 with no error
+# 500 with no error
-with no error
+# with no error
-500 with no error
+# 500 with no error
-500 with no error
+# 500 with no error
-with error
+# with error
```

### File: `mysql-test/suite/router/t/inherit_options.test`

**Changed lines:**
```diff
+--echo # no links
+--echo # no links
+--echo # with links
-
+--source ../include/mrs/wait_mrs_read_metadata.inc
+--echo # with links schema-true
+--echo # with links schema-true
+--echo # with links object-false
+--echo # 500 with error
+--echo # 500 with error
+--echo # no error
+--source ../include/mrs/wait_mrs_read_metadata.inc
+--echo # 500 with error
+--echo # 500 with error
+--echo # with no error
-
-
+--source ../include/mrs/wait_mrs_read_metadata.inc
+--echo # 500 with no error
+--echo # 500 with no error
+--echo # with no error
-
-
+--source ../include/mrs/wait_mrs_read_metadata.inc
+--echo # 500 with no error
+--echo # 500 with no error
+--echo # with error
```
