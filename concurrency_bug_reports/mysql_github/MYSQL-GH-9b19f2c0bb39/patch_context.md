# Patch Context: MYSQL-GH-9b19f2c0bb39

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/9b19f2c0bb3933e30c23fe084f263bfe1f85f225

### Commit Message
```
[PATCH] Bug#29910978 SCHEMA SYNC TAKES TOO LONG WITH VALGRIND

Problem:
--------

Schema synchronization took a sizable amount of time especially
on slower hosts. On investigation, it was discovered that fetching
the list of tables belonging to an engine was the bottleneck. The
fetch_schema_components() function instantiates each dd::Table
which caused the issue

Fix:
----

Use the new DD API functions added as part of the fix for
Bug#29906844 DD FUNCTION FOR FETCHING TABLES IN ENGINE. These
functions return the table names directly. Additionally, the
NdbApi equivalent function of obtaining table names belonging
to a schema has been tweaked to skip the NDB utility tables
which are marked as hidden in the DD. The synchronization of
these utility tables are handled as special cases by the binlog
thread and thus are of no interest during auto sync and "normal"
schema synchronization

Change-Id: I99acbea2c89ce0e84b278a48b1a70101885106dc
---
 storage/ndb/plugin/ha_ndbcluster_binlog.cc    |  4 +-
 storage/ndb/plugin/ndb_dd_client.cc           | 80 +++++++++++--------
 .../ndb/plugin/ndb_metadata_change_monitor.cc |  2 +-
 storage/ndb/plugin/ndb_ndbapi_util.cc         | 18 ++++-
 storage/ndb/plugin/ndb_ndbapi_util.h          | 10 ++-
 5 files changed, 70 insertions(+), 44 deletions(-)
```

### File: `storage/ndb/plugin/ha_ndbcluster_binlog.cc`

**Changed lines:**
```diff
-                                         ndb_tables_in_NDB)) {
+                                         &ndb_tables_in_NDB)) {
-    if (!ndb_get_table_names_in_schema(dict, schema_name, ndb_tables_in_NDB)) {
+    if (!ndb_get_table_names_in_schema(dict, schema_name, &ndb_tables_in_NDB)) {
```

### File: `storage/ndb/plugin/ndb_dd_client.cc`

**Changed lines:**
```diff
-  std::vector<const dd::Table *> tables;
-  if (m_client->fetch_schema_components(schema, &tables)) {
+  std::vector<dd::String_type> table_names;
+  if (m_client->fetch_schema_table_names_by_engine(schema, "ndbcluster",
+                                                   &table_names)) {
-  for (const dd::Table *table : tables) {
-    if (table->engine() != "ndbcluster") {
-      // Skip non NDB tables
-      continue;
-    }
-
-    // Lock the table in DD
-    if (!mdl_lock_table(schema_name, table->name().c_str())) {
+  for (const auto &name : table_names) {
+    if (!mdl_lock_table(schema_name, name.c_str())) {
-    const std::string table_name = ndb_dd_fs_name_case(table->name());
+    const std::string table_name = ndb_dd_fs_name_case(name);
-  std::vector<const dd::Table *> tables;
-  if (m_client->fetch_schema_components(schema, &tables)) {
+  // Fetch NDB table names
+  std::vector<dd::String_type> ndb_table_names;
+  if (m_client->fetch_schema_table_names_by_engine(schema, "ndbcluster",
+                                                   &ndb_table_names)) {
-
-  for (const dd::Table *table : tables) {
+  for (const auto &name : ndb_table_names) {
-    if (!mdl_lock_table(schema_name, table->name().c_str())) {
+    if (!mdl_lock_table(schema_name, name.c_str())) {
-    const std::string table_name = ndb_dd_fs_name_case(table->name());
-    if (table->engine() == "ndbcluster") {
-      ndb_tables->insert(table_name);
-    } else {
-      local_tables->insert(table_name);
+    const std::string table_name = ndb_dd_fs_name_case(name);
+    ndb_tables->insert(table_name);
+  }
+
+  // Fetch all table names
+  std::vector<dd::String_type> all_table_names;
+  if (m_client->fetch_schema_table_names_not_hidden_by_se(schema,
+                                                          &all_table_names)) {
+    return false;
+  }
+  for (const auto &name : all_table_names) {
+    // Convert the table name to lower case on platforms that have
+    // lower_case_table_names set to 2
+    const std::string table_name = ndb_dd_fs_name_case(name);
+    if (ndb_tables->find(table_name) != ndb_tables->end()) {
+      // Skip NDB table
+      continue;
... (truncated)
```

### File: `storage/ndb/plugin/ndb_metadata_change_monitor.cc`

**Changed lines:**
```diff
-  if (!ndb_get_table_names_in_schema(dict, schema_name, ndb_tables_in_NDB)) {
+  if (!ndb_get_table_names_in_schema(dict, schema_name, &ndb_tables_in_NDB)) {
```

### File: `storage/ndb/plugin/ndb_ndbapi_util.cc`

**Changed lines:**
```diff
-bool ndb_get_table_names_in_schema(
-    NdbDictionary::Dictionary *dict, const std::string &schema_name,
-    std::unordered_set<std::string> &table_names) {
+bool ndb_get_table_names_in_schema(const NdbDictionary::Dictionary *dict,
+                                   const std::string &schema_name,
+                                   std::unordered_set<std::string> *table_names,
+                                   bool skip_util_tables) {
+    if (skip_util_tables && schema_name == "mysql" &&
+        (strcmp(elmt.name, "ndb_schema") == 0 ||
+         strcmp(elmt.name, "ndb_schema_result") == 0 ||
+         strcmp(elmt.name, "ndb_sql_metadata") == 0)) {
+      // Skip NDB utility tables. These tables and marked as hidden in the DD
+      // and are handled specifically by the binlog thread
+      continue;
+    }
+
-      table_names.insert(elmt.name);
+      table_names->insert(elmt.name);
```

### File: `storage/ndb/plugin/ndb_ndbapi_util.h`

**Changed lines:**
```diff
+ * @param skip_util_tables  Controls whether the NDB utility tables i.e.
+ *                          ndb_schema, ndb_schema_result, and ndb_sql_metadata
+ *                          are included in list of table names returned or not
-bool ndb_get_table_names_in_schema(
-    NdbDictionary::Dictionary *dict, const std::string &schema_name,
-    std::unordered_set<std::string> &table_names);
+bool ndb_get_table_names_in_schema(const NdbDictionary::Dictionary *dict,
+                                   const std::string &schema_name,
+                                   std::unordered_set<std::string> *table_names,
+                                   bool skip_util_tables = true);
```
