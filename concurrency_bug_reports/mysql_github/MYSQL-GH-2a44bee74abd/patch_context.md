# Patch Context: MYSQL-GH-2a44bee74abd

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/2a44bee74abdaff6a26b1bf5a688e232844f3c3d

### Commit Message
```
[PATCH] Protect the access to stat_n_diff_key_vals[] and
 stat_n_sample_sizes[] members of dict_index_t with the
 dict_index_stat_mutex_enter() call.

This is a propagation of the fix of
Bug#53046 dict_update_statistics_low can still be run concurrently on same table
onto the persistent stats feature.
---
 storage/innobase/dict/dict0stats.c | 43 +++++++++++++++++++++++++++---
 1 file changed, 39 insertions(+), 4 deletions(-)
```

### File: `storage/innobase/dict/dict0stats.c`

**Changed lines:**
```diff
+#include "rem0types.h" /* REC_MAX_N_FIELDS */
+	dict_index_stat_mutex_enter(index);
+
+	dict_index_stat_mutex_exit(index);
+
+		dict_index_stat_mutex_enter(index);
+
+		dict_index_stat_mutex_exit(index);
+
-		ulint	i;
+		/* on stack copies of index members to minimize the
+		scope of dict_index_stat_mutex; the maximum number
+		of elements is the max value of index->n_uniq */
+		ib_uint64_t	stat_n_diff_key_vals[REC_MAX_N_FIELDS];
+		ib_uint64_t	stat_n_sample_sizes[REC_MAX_N_FIELDS];
+		ulint		n_uniq;
+		ulint		i;
-		for (i = 1; i <= dict_index_get_n_unique(index); i++) {
+		n_uniq = dict_index_get_n_unique(index);
+
+		dict_index_stat_mutex_enter(index);
+
+		ut_ad(n_uniq + 1 <= UT_ARR_SIZE(stat_n_diff_key_vals));
+
+		memcpy(stat_n_diff_key_vals, index->stat_n_diff_key_vals,
+		       (n_uniq + 1) * sizeof(index->stat_n_diff_key_vals[0]));
+
+		ut_ad(n_uniq + 1 <= UT_ARR_SIZE(stat_n_sample_sizes));
+
+		memcpy(stat_n_sample_sizes, index->stat_n_sample_sizes,
+		       (n_uniq + 1) * sizeof(index->stat_n_sample_sizes[0]));
+
+		dict_index_stat_mutex_exit(index);
+
+		for (i = 1; i <= n_uniq; i++) {
-				index->stat_n_diff_key_vals[i],
-				&index->stat_n_sample_sizes[i],
+				stat_n_diff_key_vals[i],
+				&stat_n_sample_sizes[i],
+		dict_index_stat_mutex_enter(index);
+
+
+		dict_index_stat_mutex_exit(index);
```
