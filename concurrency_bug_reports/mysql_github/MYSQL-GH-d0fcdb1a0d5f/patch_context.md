# Patch Context: MYSQL-GH-d0fcdb1a0d5f

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/d0fcdb1a0d5fc31e4326b70384a9f56414fd0f9a

### Commit Message
```
[PATCH] Bug#36554026 Ndb : optimized_node_selection control and
 behaviour issues

Extend testing of the ndb_optimized_node_selection variable in
MySQL Server, and fix a few issues.

ndb_optimized_node_selection MTR test is extended to give some
coverage of :
 - Table types : Read Primary, Read Backup, Fully Replicated
 - O_N_S variants : 0,1,2,3

Surfaced issues :

 - Reading and Setting optimized_node_selection option on
   (one of) the ndb_cluster_connection objects and/or on
   the session's Ndb object with implications for thread
   safety, testability, behaviour
 - Two Round-robin unhinted transaction issues :
   - Proximity ignoring Round-robin algorithm logic error
     resulting in imbalance.
   - Proximity info used in some cases even when
     optimized_node_selection is disabled.

Changes
 - Avoid setting/clearing ndb_cluster_connection
   optimized_node_selection value
   - Rename the variable to indicate that it's a
     connection default
   - Modify NdbApi level code to consistently use
     the Ndb session object's value for decisions
   - Modify ha_ndbcluster code to consistently set
     the Ndb object's optimized_node_selection value
     prior to starting a transaction

 - Fix Round-robin bugs.

Change-Id: I7205837bc3672110490d23c2470a95a963237e3d
---
 .../ndb/r/ndb_optimized_node_selection.result | 210 +++++++++++++++++-
 .../ndb/t/ndb_optimized_node_selection.test   | 114 +++++++++-
 storage/ndb/include/ndbapi/Ndb.hpp            |   3 +
 .../include/ndbapi/ndb_cluster_connection.hpp |   2 +
 storage/ndb/plugin/ha_ndbcluster.cc           |   6 +-
 storage/ndb/src/ndbapi/Ndb.cpp                |   4 +
 storage/ndb/src/ndbapi/Ndbinit.cpp            |   2 +-
 .../ndb/src/ndbapi/ndb_cluster_connection.cpp |  26 ++-
 .../ndbapi/ndb_cluster_connection_impl.hpp    |   2 +-
 9 files changed, 356 insertions(+), 13 deletions(-)
```

### File: `mysql-test/suite/ndb/r/ndb_optimized_node_selection.result`

**Changed lines:**
```diff
-set global ndb_optimized_node_selection=3;
+SET @@global.ndb_optimized_node_selection = @global_start_value;
+Test behaviours within each variant
+create table t1 (a int primary key, b int) engine=ndb comment="NDB_TABLE=READ_BACKUP=0";
+insert into t1 values (0,0), (1,1), (2,2), (3,3), (4,4), (5,5), (6,6), (7,7), (8,8), (9,9);
+create table basecounts (node_id int primary key, transcount int) engine=innodb;
+set ndb_optimized_node_selection=0;
+show variables like 'ndb_optimized_node_selection';
+Variable_name	Value
+ndb_optimized_node_selection	0
+READ PRIMARY o-n-s 0 case Hinted autocommit select by pk
+node_id	balance
+1	HALF
+2	HALF
+READ PRIMARY o-n-s 0 case Unhinted table scan
+node_id	balance
+1	HALF
+2	HALF
+READ PRIMARY o-n-s 0 case Autocommit update by pk
+node_id	balance
+1	HALF
+2	HALF
+set ndb_optimized_node_selection=1;
+show variables like 'ndb_optimized_node_selection';
+Variable_name	Value
+ndb_optimized_node_selection	1
+READ PRIMARY o-n-s 1 case Hinted autocommit select by pk
+node_id	balance
+1	HALF
+2	HALF
+READ PRIMARY o-n-s 1 case Unhinted table scan
+node_id	balance
+1	HALF
+2	HALF
+READ PRIMARY o-n-s 1 case Autocommit update by pk
+node_id	balance
+1	HALF
+2	HALF
+set ndb_optimized_node_selection=2;
+show variables like 'ndb_optimized_node_selection';
+Variable_name	Value
+ndb_optimized_node_selection	2
+READ PRIMARY o-n-s 2 case Hinted autocommit select by pk
+node_id	balance
+1	NONE
+2	ALL
+READ PRIMARY o-n-s 2 case Unhinted table scan
+node_id	balance
+1	HALF
+2	HALF
... (truncated)
```

### File: `mysql-test/suite/ndb/t/ndb_optimized_node_selection.test`

**Changed lines:**
```diff
+--connection default
-set global ndb_optimized_node_selection=3;
-# does not work for some reason
-#SET @@global.ndb_optimized_node_selection = @global_start_value;
+SET @@global.ndb_optimized_node_selection = @global_start_value;
+
+--echo Test behaviours within each variant
+
+--let $dist=0
+
+while ($dist < 3)
+{
+  if ($dist == 0)
+  {
+    --let $distname=READ PRIMARY
+    create table t1 (a int primary key, b int) engine=ndb comment="NDB_TABLE=READ_BACKUP=0";
+  }
+  if ($dist == 1)
+  {
+    --let $distname=READ BACKUP
+    create table t1 (a int primary key, b int) engine=ndb comment="NDB_TABLE=READ_BACKUP=1";
+  }
+  if ($dist == 2)
+  {
+    --let $distname=FULLY REPLICATED
+    create table t1 (a int primary key, b int) engine=ndb comment="NDB_TABLE=FULLY_REPLICATED=1";
+  }
+
+  insert into t1 values (0,0), (1,1), (2,2), (3,3), (4,4), (5,5), (6,6), (7,7), (8,8), (9,9);
+
+  create table basecounts (node_id int primary key, transcount int) engine=innodb;
+
+  --let $val=0
+
+  while ($val < 4)
+  {
+    --eval set ndb_optimized_node_selection=$val
+    show variables like 'ndb_optimized_node_selection';
+
+    --let $case=0
+    while ($case < 3)
+    {
+      --disable_query_log
+      --disable_result_log
+      # Initial query ideally doing any e.g. stats fetches
+      select * from test.t1 where a=0;
+
+      delete from basecounts;
+      insert into basecounts
+          select node_id, sum(val)
... (truncated)
```

### File: `storage/ndb/include/ndbapi/Ndb.hpp`

**Changed lines:**
```diff
+
+  // Set optimized node selection value for this object
+  void set_optimized_node_selection(int val);
```

### File: `storage/ndb/include/ndbapi/ndb_cluster_connection.hpp`

**Changed lines:**
```diff
+  // Set optimized node selection value used for Ndb objects created
+  // from this connection.
```

### File: `storage/ndb/plugin/ha_ndbcluster.cc`

**Changed lines:**
```diff
+
+  /* Set thread's Ndb object's optimized_node_selection (locality) value */
+  get_thd_ndb(thd)->ndb->set_optimized_node_selection(
+      THDVAR(thd, optimized_node_selection) & 1);
-  const uint opti_node_select = THDVAR(table->in_use, optimized_node_selection);
-  m_thd_ndb->connection->set_optimized_node_selection(opti_node_select & 1);
```

### File: `storage/ndb/src/ndbapi/Ndb.cpp`

**Changed lines:**
```diff
+
+void Ndb::set_optimized_node_selection(int val) {
+  theImpl->m_optimized_node_selection = val;
+}
```

### File: `storage/ndb/src/ndbapi/Ndbinit.cpp`

**Changed lines:**
```diff
-      m_ndb_cluster_connection.m_optimized_node_selection;
+      m_ndb_cluster_connection.m_conn_default_optimized_node_selection;
```

### File: `storage/ndb/src/ndbapi/ndb_cluster_connection.cpp`

**Changed lines:**
```diff
-  m_impl.m_optimized_node_selection = val;
+  // Set default value used for new Ndb objects
+  m_impl.m_conn_default_optimized_node_selection = val;
-      m_optimized_node_selection(1),
+      m_conn_default_optimized_node_selection(1),
-  if (my_location_domain_id == 0) {
+  if (my_location_domain_id == 0 || !impl_ndb->m_optimized_node_selection) {
+    // No preference among nodes
-  if (!m_impl.m_optimized_node_selection) {
+  if (!impl_ndb->m_optimized_node_selection) {
+     * Algorithm
+     * - Check all supplied candidate nodes
+     *   (those holding replicas of the partition)
+     * - Initially choose the first partition as best
+     * - Choose another partition if it has lower hint usage so that
+     *   requests are balanced across nodes holding partitions.
+      /* Check usage of candidate node, choose if it's the lowest so far */
-        if (nodes_arr[i].id == j) {
+        if (nodes_arr[i].id == candidate_node) {
+     * Algorithm :
+     *   Check each candidate node to find the node(s) with closest
+     *     proximity (lowest adjusted_group)
+     *   Within candidates with the same proximity, choose node
+     *     with lowest hint count (load balance)
+          // Further matches can only be the same or worse, stop
+          // search on this candidate.
```

### File: `storage/ndb/src/ndbapi/ndb_cluster_connection_impl.hpp`

**Changed lines:**
```diff
-  int m_optimized_node_selection;
+  int m_conn_default_optimized_node_selection;
```
