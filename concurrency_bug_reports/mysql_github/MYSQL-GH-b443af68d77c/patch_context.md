# Patch Context: MYSQL-GH-b443af68d77c

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b443af68d77c8c9ff66bcbf197000c382d7cd94e

### Commit Message
```
[PATCH] Bug #14117145     SPURIOUS TEST FAILURES, TEST
 PERFORMANCE_SCHEMA.CONNECTION

Details:
 - There were continuous disconnect statements one after another,
   without synchronization. That was causing race conditions.

Fix:
 - Wait for each disconnect to finish explicitly and then do
   further disconnect.
---
 .../perfschema/include/connection_load.inc    | 35 +++++++++++++++++++
 1 file changed, 35 insertions(+)
```

### File: `mysql-test/suite/perfschema/include/connection_load.inc`

**Changed lines:**
```diff
+
+# Wait for the disconnect to complete
+let $wait_condition=
+  select count(*) = 5 from performance_schema.threads
+  where `TYPE`='FOREGROUND' and PROCESSLIST_USER like 'user%';
+--source include/wait_condition.inc
+
+
+# Wait for the disconnect to complete
+let $wait_condition=
+  select count(*) = 4 from performance_schema.threads
+  where `TYPE`='FOREGROUND' and PROCESSLIST_USER like 'user%';
+--source include/wait_condition.inc
+
+
+# Wait for the disconnect to complete
+let $wait_condition=
+  select count(*) = 3 from performance_schema.threads
+  where `TYPE`='FOREGROUND' and PROCESSLIST_USER like 'user%';
+--source include/wait_condition.inc
+
+
+# Wait for the disconnect to complete
+let $wait_condition=
+  select count(*) = 2 from performance_schema.threads
+  where `TYPE`='FOREGROUND' and PROCESSLIST_USER like 'user%';
+--source include/wait_condition.inc
+
+
+# Wait for the disconnect to complete
+let $wait_condition=
+  select count(*) = 1 from performance_schema.threads
+  where `TYPE`='FOREGROUND' and PROCESSLIST_USER like 'user%';
+--source include/wait_condition.inc
+
```
