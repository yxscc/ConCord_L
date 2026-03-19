# Patch Context: MYSQL-GH-6a04a659f337

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/6a04a659f337074fc3b0ec2c6fa18f3a99017b85

### Commit Message
```
[PATCH] Bug#37271715 	[ERROR] [MY-013183] [InnoDB] Assertion
 failure: dict0stats.cc:456:table->stat_in

The queries on performance_schema.data_locks and data_lock_waits tables
were accessing the dict_sys hashtable which contains dict_table_t
objects to access the table->locks list of locks for a given table.
This code correctly incremented and decremented table->n_ref_count when
doing so by using dd_table_open_on_id_in_mem(..) and dd_table_close(..).
However, this access pattern seems to interfere with the logic of table
creation and dropping (or both in case of TRUNCATE TABLE) in two ways:

1. The logic of table creation (also reused by truncate) tries to
   populate the stats and expects that they will not be deinitialized
   until it finishes persisting them. However, it didn't increment
   n_ref_count, so when P_S called dd_table_close() it saw n_ref_count
   equal to 0 and thus called dict_stats_deinit().
   To solve this problem the call to dd_table_close() was replaced with
   table->release() which is what remains from dd_table_close(), if we
   ignore the code related to calling dict_stats_deinit() which seemed
   to be not a very important piece of logic for handling FLUSH TABLES.
   This difference could only matter in case n_ref_count indeed become
   0 due to call to table->release(), but in this patch this is called
   in the same critical section protected by dict_sys->mutex in which
   the P_S code incremented it, which, combined with the fact that
   increments only happen under dict_sys->mutex (see:
   dict_table::acquire) means the n_ref_count had to be 0 right before
   P_S acquired dict_sys->mutex, which in turn means, that if whoever
   wanted the stats to be deinitialized should have already done that,
   when the n_ref_count dropped to 0 earlier.

2. The logic of dropping the table (also reused in truncate) was
   assumming that the n_ref_count must be zero. It is not clear where
   this assumption comes from, but plausibly it follows from s
```

### File: `storage/innobase/handler/p_s.cc`

**Changed lines:**
```diff
-
-    dict_table_t *table = dd_table_open_on_id_in_mem(row.lock_table_id, false);
-
-    if (table != nullptr) {
-      {
-        locksys::Shard_latch_guard guard{UT_LOCATION_HERE, *table};
-        const lock_t *lock = lock_find_table_lock_by_guid(table, row.lock_guid);
-        if (lock != nullptr) {
-          std::forward<F>(f)(*lock, lock_type, ULINT_UNDEFINED);
-        }
+    locksys::find_on_table(row.lock_table_id, [&](const lock_t &lock) {
+      if (lock_guid_t(lock) == row.lock_guid) {
+        std::forward<F>(f)(lock, lock_type, ULINT_UNDEFINED);
+        return true;
-
-      dd_table_close(table, nullptr, nullptr, false);
-    }
+      return false;
+    });
```

### File: `storage/innobase/include/lock0iter.h`

**Changed lines:**
```diff
+
+/** A helper method to access dict_table_t::locks list in a way which is
+safe against the case another thread is trying to drop or truncate the table.
+The main challenge it solves is how to do that without acquiring an MDL.
+@param[in]  table_id  The id of the table, locks of which we want to visit
+@param[in]  visitor   The visitor function which will be called for each lock
+                      on the table.
+                      It might be not called at all, in case the table is no
+                      longer found in the hash, or has no locks.
+                      If it is called, then it is called under protection of
+                      shard mutex for this table_id.
+                      To stop iteration the visitor can return true.
+*/
+void find_on_table(const table_id_t table_id,
+                   std::function<bool(const lock_t &)> visitor);
+
```

### File: `storage/innobase/include/lock0lock.h`

**Changed lines:**
```diff
-/** Inspect the lock queue associated with the given table in search for a lock
-which has guid equal to the given one.
-Caller should hold a latch on the shard containing this table's locks.
-@param[in]  table         the table, for which we expect the lock
-@param[in]  guid          the guid of the lock we seek for
-@return the lock with a given guid or nullptr if no such lock */
-const lock_t *lock_find_table_lock_by_guid(const dict_table_t *table,
-                                           const lock_guid_t &guid);
-
```

### File: `storage/innobase/lock/lock0iter.cc`

**Changed lines:**
```diff
-  dict_table_t *table = dd_table_open_on_id_in_mem(table_id, false);
-  if (table != nullptr) {
-    {
-      locksys::Shard_latch_guard table_latch_guard{UT_LOCATION_HERE, *table};
-      for (lock_t *lock : table->locks) {
-        std::forward<F>(f)(*lock);
-      }
-    }
-    dd_table_close(table, nullptr, nullptr, false);
-  }
+  locksys::find_on_table(table_id, [&](const lock_t &lock) {
+    std::forward<F>(f)(lock);
+    return false;
+  });
+
+void find_on_table(const table_id_t table_id,
+                   std::function<bool(const lock_t &)> visitor) {
+  /* A thread which is dropping the table is not expecting the n_ref_count
+  to be above 0 (or 1 if we count the thread itself), because it holds exclusive
+  MDL on the table, and so nobody else should be accessing it. Yet, this method
+  here will call dd_table_open_on_id_in_mem(..) which is incrementing
+  n_ref_count. However, before releasing dict_sys->mutex it will decrement
+  n_ref_count again by calling table->release(), so the dropping thread should
+  not observe the state with elevated n_ref_count, because it checks it while
+  holding the dict_sys->mutex. Because visitor might be quite heavy, we do so,
+  before calling visitor. This, however, means visitor is called without holding
+  dict_sys->mutex nor even n_ref_count protection, thus it is crucial, that we
+  ensure table is not freed by other means: namely we verified that there is at
+  least one lock in table->locks, and we keep the shard mutex which prevents
+  anyone from releasing it - this is sufficient, and a technique already used in
+  other parts of the lock_sys, because one can not free a dict_table_t unless
+  all locks are released first. One drawback of this approach is that we acquire
+  lock_sys shard mutex, while holding dict_sys->mutex. To minimize the impact of
+  doing so, we only do so if table->locks appears non-empty - which we can check
+  without any mutex because it is an atomic. Of course, because we don't hold
+  any mutex, there's nothing preventing anyone from adding or removing locks on
+  this table, but this is fine, as we do not promise at which exact moment
+  during the call table->locks are inspected, so we can pick a convenient
+  linearization moment, or even check it twice, and the caller can't complain.
+  There are important reasons we use table->release() instead of a more regular
+  dict_table_close or dd_table_close:
+     - The dict_table_close, as a side effect might call dict_stats_deinit()
+       when the n_ref_count drops to zero, which could interfere with
+       create_table_info_t::create_table_update_dict() which is calling
+       dict_stats_update() without properly bumping the n_ref_count.
+       In worst case, our thread could deinitialize the stats just before
+       dict_stats_save() is called from dict_stats_update() to persist them.
+     - The dict_table_close() calls table->lock() which would violate latching
+       order if done while holding lock sys shard mutex.
+     - It's a bit cheaper and we try to not hog dict_sys->mutex */
... (truncated)
```

### File: `storage/innobase/lock/lock0lock.cc`

**Changed lines:**
```diff
-const lock_t *lock_find_table_lock_by_guid(const dict_table_t *table,
-                                           const lock_guid_t &guid) {
-  ut_ad(locksys::owns_table_shard(*table));
-  for (const lock_t *lock : table->locks) {
-    if (lock_guid_t(*lock) == guid) {
-      return lock;
-    }
-  }
-  return nullptr;
-}
-
```
