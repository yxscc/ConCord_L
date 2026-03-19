# Patch Context: MYSQL-GH-67c58ce10b08

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/67c58ce10b087847bf6cec9387424710e5a19ea9

### Commit Message
```
[PATCH] Bug#27493841 - Fix PB2 failures in ndb.clusterj

ndb.clusterj fails in PB2 due to failure in ReconnectTest(WL#9545).
Fix that by making the following changes

ReconnectTest.java
  - Added synchronization between threads
  - Little clean up in StuffToDo class to remove unused
    methods/variables
SessionFactoryImpl.java
  - Removed a redundant assignment
---
 .../clusterj/core/SessionFactoryImpl.java     |  5 +-
 .../testsuite/clusterj/ReconnectTest.java     | 71 +++++++++++--------
 2 files changed, 45 insertions(+), 31 deletions(-)
```

### File: `storage/ndb/clusterj/clusterj-core/src/main/java/com/mysql/clusterj/core/SessionFactoryImpl.java`

**Changed lines:**
```diff
-   Copyright (c) 2010, 2017, Oracle and/or its affiliates. All rights reserved.
+   Copyright (c) 2010, 2018, Oracle and/or its affiliates. All rights reserved.
+            // set the reconnect timeout to the current value
-            // set the reconnect timeout to the current value
-            CLUSTER_RECONNECT_TIMEOUT = timeout;
```

### File: `storage/ndb/clusterj/clusterj-test/src/main/java/testsuite/clusterj/ReconnectTest.java`

**Changed lines:**
```diff
-   Copyright (c) 2010, 2017, Oracle and/or its affiliates. All rights reserved.
+   Copyright (c) 2010, 2018, Oracle and/or its affiliates. All rights reserved.
-import com.mysql.clusterj.ClusterJDatastoreException;
-    private long sleepBeforeReconnectMillis = 1;
+    // member variables for synchronization between threads
+    private int numberOfThreadsReady = 0;
+    final private Object numberOfThreadsReadySync = new Object();
+
+    private void incrementNumberOfThreadsReady() {
+        synchronized (numberOfThreadsReadySync) {
+            numberOfThreadsReady++;
+            numberOfThreadsReadySync.notify();
+        }
+    }
+
+    private void waitUntilAtleastNumberOfThreadsReady(int value) {
+        synchronized (numberOfThreadsReadySync) {
+            while(numberOfThreadsReady < value) {
+                logger.warn("Waiting on " + value);
+                try {
+                    numberOfThreadsReadySync.wait();
+                } catch (InterruptedException ie) {
+                    ie.printStackTrace();
+                }
+            }
+        }
+    }
+
-        // create the thread that misbehaves
+        // create and start the thread that misbehaves
-        threads.add(misbehaving);
+        misbehaving.start();
+        // wait for it to begin
+        waitUntilAtleastNumberOfThreadsReady(1);
+        // wait until atleast one StuffToDo thread is ready
+        waitUntilAtleastNumberOfThreadsReady(2);
-        sleep(sleepBeforeReconnectMillis);
+        threads.add(misbehaving);
+            // increment status to indicate we are running
+            incrementNumberOfThreadsReady();
+            // tell that this thread is ready
+            incrementNumberOfThreadsReady();
-                    Customer customer = null;
-                    List<Customer> newCustomers = new ArrayList<Customer>(numberOfNewCustomersPerThread);
-                    Order order = null;
-                    List<Order> newOrders = new ArrayList<Order>(
-                            numberOfNewCustomersPerThread * numberOfNewOrdersPerNewCustomer);
+                    Customer newCustomer = null;
+                    List<Order> newOrders = new ArrayList<Order>(numberOfNewOrdersPerNewCustomer);
-                    customer = createCustomer(localSession, String.valueOf(Thread.currentThread().getId()));
... (truncated)
```
