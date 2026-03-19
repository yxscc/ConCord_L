# Patch Context: MYSQL-GH-b7794f197cf0

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/b7794f197cf0fa0566fda50d03731d23f67f4651

### Commit Message
```
[PATCH] Fixed the unit tests for the scheduler to not release the
 temp lock it needs to take in order to addapt the mysql APIs to the STL apis
 for conditional variables.

Approved by Miroslav Rajcic <miroslav.rajcic@oracle.com>
---
 .../include/mock/mysql_cond_v1_native.cc            | 13 ++++++++-----
 1 file changed, 8 insertions(+), 5 deletions(-)
```

### File: `components/libminchassis/gunit_harness/include/mock/mysql_cond_v1_native.cc`

**Changed lines:**
```diff
+  lck.release();
-  return cond->wait_until(lck, mock_clock::from_time_t(abstime->tv_sec) +
-                                   nanoseconds(abstime->tv_nsec)) ==
-                 cv_status::timeout
-             ? 1
-             : 0;
+  int ret = cond->wait_until(lck, mock_clock::from_time_t(abstime->tv_sec) +
+                                      nanoseconds(abstime->tv_nsec)) ==
+                    cv_status::timeout
+                ? 1
+                : 0;
+  lck.release();
+  return ret;
```
