# Patch Context: MYSQL-GH-10c4ba9677c4

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/10c4ba9677c42cd10bfd49833050dc3120840a6d

### Commit Message
```
[PATCH] Backport of NDBT_Test functionality to identify parallel
 steps

Originally committed in :
commit 4329a1385304788d642d0dec34174a6cd7842eb7
Author: Frazer Clement <frazer.clement@oracle.com>
Date:   Fri Oct 8 23:54:33 2021 +0100

    Bug #32478380 DEADLOCK TIMEOUT DUE TO PROBLEM IN REDO LOG QUEUE HANDLING

Originally
Approved by : Maitrayi Sabaratnam <maitrayi.sabaratnam@oracle.com>

Change-Id: Idcd159d0da98b6ed4c8542895fcfbaa962a75240
---
 storage/ndb/test/include/NDBT_Test.hpp | 26 +++++++++++++++---
 storage/ndb/test/src/NDBT_Test.cpp     | 38 +++++++++++++++++++++++---
 2 files changed, 56 insertions(+), 8 deletions(-)
```

### File: `storage/ndb/test/include/NDBT_Test.hpp`

**Changed lines:**
```diff
-   Copyright (c) 2003, 2024, Oracle and/or its affiliates.
+   Copyright (c) 2003, 2025, Oracle and/or its affiliates.
+
+  /**
+   * get a subrange of records - useful for splitting work amongst
+   * threads and avoiding contention.
+   */
+  static
+  void getRecordSubRange(int records,
+                         int rangeCount,
+                         int rangeId,
+                         int& startRecord,
+                         int& stopRecord);
+
+  /* Parallel steps : Step x/y (x counting from 0) */
+  int getStepTypeNo() { return step_type_no; }
+  int getStepTypeCount() { return step_type_count; }
-
+  int step_type_no;
+  int step_type_count;
-		    NDBT_TESTFUNC* pfunc);
+		    NDBT_TESTFUNC* pfunc,
+                    int num = 0,
+                    int count = 1);
-    pts = new NDBT_ParallelStep(pt, #stepfunc, stepfunc); \
+    pts = new NDBT_ParallelStep(pt, #stepfunc, stepfunc, i, num);     \
```

### File: `storage/ndb/test/src/NDBT_Test.cpp`

**Changed lines:**
```diff
-   Copyright (c) 2003, 2024, Oracle and/or its affiliates.
+   Copyright (c) 2003, 2025, Oracle and/or its affiliates.
+void NDBT_Context::getRecordSubRange(int records,
+                                     int rangeCount,
+                                     int rangeId,
+                                     int& startRecord,
+                                     int& stopRecord)
+{
+  int recordsPerStep = records / rangeCount;
+  if (recordsPerStep == 0)
+  {
+    recordsPerStep = 1;
+  }
+  startRecord = rangeId * recordsPerStep;
+  stopRecord = startRecord + recordsPerStep;
+
+  if (stopRecord > records)
+  {
+    stopRecord = records;
+  }
+  if (startRecord >= records)
+  {
+    startRecord = stopRecord = 0;
+  }
+}
+
-  testcase(ptest), step_no(-1), m_ndb(NULL)
+  testcase(ptest), step_no(-1), step_type_no(0),
+  step_type_count(1), m_ndb(NULL)
-				     const char* pname, 
-				     NDBT_TESTFUNC* pfunc)
+                                     const char* pname,
+                                     NDBT_TESTFUNC* pfunc,
+                                     int num,
+                                     int count)
+  require(num < count);
+  step_type_no = num;
+  step_type_count = count;
```
