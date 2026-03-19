# Patch Context: MYSQL-GH-71de29f92197

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/71de29f92197db9c71e5023858e171dcf9c2265a

### Commit Message
```
[PATCH] Bug #28366531 "LOCK ORDER VIOLATION, OPEN_TABLE(),
 TABLE_SHARE::LOCK_HA_DATA - LOCK_TABLE_CACHE"

Lock Order tool complained about different order of acquisition of
TABLE_SHARE::LOCK_ha_data and LOCK_table_cache locks in code
responsible for opening and closing InnoDB partitioned tables.

When open table instance was removed from Table Cache we have
acquired LOCK_table_cache lock first and then called ha_innopart::close()
method which acquired TABLE_SHARE::LOCK_ha_data lock. OTOH code
which is responsible for opening table/adding it to Table Cache
called ha_innopart::open() method which acquired TABLE_SHARE::LOCK_ha_data
and then in some cases tried to access Data Dictionary, which led
to access to Table Cache and LOCK_table_cache lock acquisition.

In theory such discrepancy order of lock acquisition could have led
to deadlock, although this was extremely unlikely in practice.

This patch solves the problem by changing ha_innopart::open() code
to temporarily release TABLE_SHARE::LOCK_ha_data when code which
might require Data Dictionary access is called.

There is no test case as the deadlock was hard to repeat (if possible
at all).
---
 storage/innobase/handler/ha_innopart.cc | 191 +++++++++++++++++-------
 storage/innobase/handler/ha_innopart.h  |  38 ++++-
 2 files changed, 172 insertions(+), 57 deletions(-)
```

### File: `storage/innobase/handler/ha_innopart.cc`

**Changed lines:**
```diff
-@param[in]	part_id		Partition id
+@param[out]	part_dict_table	InnoDB table for partition
-    const dd::Partition *dd_part, const char *part_name, uint part_id) {
+    const dd::Partition *dd_part, const char *part_name,
+    dict_table_t **part_dict_table) {
-  m_table_parts[part_id] = part_table;
+  *part_dict_table = part_table;
-/** Initialize the share with table and indexes per partition.
+/** Increment share and InnoDB tables reference counters. */
+void Ha_innopart_share::increment_ref_counts() {
+#ifdef UNIV_DEBUG
+  if (m_table_share->tmp_table == NO_TMP_TABLE) {
+    mysql_mutex_assert_owner(&m_table_share->LOCK_ha_data);
+  }
+#endif /* UNIV_DEBUG */
+
+  ut_ad(m_table_parts != nullptr);
+  ut_ad(m_ref_count >= 1);
+  ut_ad(m_tot_parts > 0);
+
+  m_ref_count++;
+
+  /* Increment dict_table_t reference count for all partitions */
+  mutex_enter(&dict_sys->mutex);
+  for (uint i = 0; i < m_tot_parts; i++) {
+    dict_table_t *table = m_table_parts[i];
+    table->acquire();
+    ut_ad(table->get_ref_count() >= m_ref_count);
+  }
+  mutex_exit(&dict_sys->mutex);
+}
+
+/** Open InnoDB tables for partitions and return them as array.
-@param[in]	part_info	Partition info (partition names to use).
-@param[in]	table_name	Table name (db/table_name).
-@return	false on success else true. */
-bool Ha_innopart_share::open_table_parts(THD *thd, const TABLE *table,
-                                         const dd::Table *dd_table,
-                                         partition_info *part_info,
-                                         const char *table_name) {
+@param[in]	part_info	Partition info (partition names to use)
+@param[in]	table_name	Table name (db/table_name)
+@return	Array on InnoDB tables on success else nullptr. */
+dict_table_t **Ha_innopart_share::open_table_parts(THD *thd, const TABLE *table,
+                                                   const dd::Table *dd_table,
+                                                   partition_info *part_info,
+                                                   const char *table_name) {
-  uint ib_num_index;
-  uint mysql_num_index;
-  bool index_loaded = true;
... (truncated)
```

### File: `storage/innobase/handler/ha_innopart.h`

**Changed lines:**
```diff
-  /** Initialize the share with table and indexes per partition.
+  /** Return whether share has opened InnoDB tables for partitions. */
+  bool has_table_parts() const { return (m_table_parts != nullptr); }
+
+  /** Increment share and InnoDB tables reference counters. */
+  void increment_ref_counts();
+
+  /** Open InnoDB tables for partitions and return them as array.
+  @return	Array on InnoDB tables on success else nullptr. */
+  static dict_table_t **open_table_parts(THD *thd, const TABLE *table,
+                                         const dd::Table *dd_table,
+                                         partition_info *part_info,
+                                         const char *table_name);
+
+  /** Initialize the share with table and indexes per partition.
+  @param[in]	table		MySQL table definition
+  @param[in]	part_info	Partition info (partition names to use)
+  @param[in]	table_parts	Array of InnoDB tables for partitions.
-  bool open_table_parts(THD *thd, const TABLE *table, const dd::Table *dd_table,
-                        partition_info *part_info, const char *table_name);
+  bool set_table_parts_and_indexes(const TABLE *table,
+                                   partition_info *part_info,
+                                   dict_table_t **table_parts);
+  /** Close InnoDB tables for partitions.
+  @param[in]	table_parts	Array of InnoDB tables for partitions.
+  @param[in]	tot_parts       Number of partitions. */
+  static void close_table_parts(dict_table_t **table_parts, uint tot_parts);
+
-  @param[in]	part_id		Partition id
+  @param[out]	part_dict_table	InnoDB table for partition
-  bool open_one_table_part(dd::cache::Dictionary_client *client, THD *thd,
-                           const TABLE *table, const dd::Partition *dd_part,
-                           const char *part_name, uint part_id);
+  static bool open_one_table_part(dd::cache::Dictionary_client *client,
+                                  THD *thd, const TABLE *table,
+                                  const dd::Partition *dd_part,
+                                  const char *part_name,
+                                  dict_table_t **part_dict_table);
```
