# Patch Context: MYSQL-GH-10b3aaa5e883

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/10b3aaa5e883ed8d6bea23a1d703800f42cfd851

### Commit Message
```
[PATCH] Bug#36302624 performance_schema.data_lock_waits is generated
 with O(N^3) complexity

This patch changes the way locks are being reported to performance_schema.data_locks
and .data_lock_waits, from the old way which iterated over transaction (reporting
all locks of a transaction in one go) to new way in which locks are reported by
iterating over tables (each dict_table_t has own lock queue) and then "buckets"
(index pages are hashed into buckets).
This way we can make latching more granular - only latch the shard of lock-sys
which holds locks for given table, or the given bucket. This also helps
limit the memory usage: each transaction can lock a given resource in
given mode only once, so number on a table or given row is O(|trxs|). A
single bucket usually contains O(1) pages, and each page can't have more
than several thousands records, so the batch is bounded by
O(|trxs|*UNIV_PAGE_SIZE) or so.

The new approach also changes ENGINE_LOCK_IDs to be not only immutable, but also,
unique over time, so there's no ABA problems.

This patch is an adaptation of a very old patch from RB:21707
which was meant as a solution to
Bug #29024344 QUERY ON PERFORMANCE_SCHEMA.DATA_LOCKS CAUSES REPLICATION ISSUES

That old patch got approved by reviewers back then, but was never pushed
to mysql-trunk because we couldn't reproduce the original problem, thus
couldn't demonstrate that it fixes it.

Note: if you compare the diff you can download from RB, to this
particular commit, you'll see a lot of small differences:
* constraint_check_locks_in_read_committed test got --sorted_results
* innodb_bug33405696 test was adjusted for new ENGINE_LOCK_ID format
* innodb_data_locks_resize test uses spaces instead of tabs
* dict_get_all_table_ids() uses the new for(..) loop syntax available
* Innodb_data_lock_inspector already has override keywords in mysql-trunk
* code removed from p_s.cc is different as it evolved over years
* doxygen in p_s.cc now has proper explanation of the algorithm

```

### File: `include/mysql/psi/psi_data_lock.h`

**Changed lines:**
```diff
-    @return true if the iterator is done
-  virtual bool fetch(PSI_server_data_lock_container *container,
+  virtual void fetch(PSI_server_data_lock_container *container,
-    @return true if the iterator is done
-  virtual bool fetch(PSI_server_data_lock_wait_container *container,
+  virtual void fetch(PSI_server_data_lock_wait_container *container,
```

### File: `mysql-test/suite/innodb/r/constraint_check_locks_in_read_committed.result`

**Changed lines:**
```diff
-a	RECORD	S,GAP	GRANTED	3, 3
+a	RECORD	S,GAP	GRANTED	3, 3
+PRIMARY	RECORD	X,REC_NOT_GAP	GRANTED	0
-PRIMARY	RECORD	X,REC_NOT_GAP	GRANTED	0
-a	RECORD	X,REC_NOT_GAP	GRANTED	0, 0
-a	RECORD	X,GAP	GRANTED	0, 0
+a	RECORD	X,GAP	GRANTED	0, 0
+a	RECORD	X,REC_NOT_GAP	GRANTED	0, 0
```

### File: `mysql-test/suite/innodb/r/innodb_bug33405696.result`

**Changed lines:**
```diff
-RETURN SUBSTRING_INDEX(SUBSTRING_INDEX(engine_lock_id, ':', 3), ':', -1);
+RETURN SUBSTRING_INDEX(SUBSTRING_INDEX(engine_lock_id, ':', 4), ':', -1);
```

### File: `mysql-test/suite/innodb/r/innodb_i_s_innodb_trx.result`

**Changed lines:**
```diff
-trx_requested_lock_id	varchar(105)	YES			
+trx_requested_lock_id	varchar(126)	YES			
```

### File: `mysql-test/suite/innodb/t/constraint_check_locks_in_read_committed.test`

**Changed lines:**
```diff
+    --sorted_result
```

### File: `mysql-test/suite/innodb/t/innodb_bug33405696.test`

**Changed lines:**
```diff
-RETURN SUBSTRING_INDEX(SUBSTRING_INDEX(engine_lock_id, ':', 3), ':', -1);
+RETURN SUBSTRING_INDEX(SUBSTRING_INDEX(engine_lock_id, ':', 4), ':', -1);
```

### File: `mysql-test/suite/perfschema/r/innodb_data_locks_resize.result`

**Changed lines:**
```diff
+CREATE TABLE t1 (
+id INT PRIMARY KEY
+) ENGINE=InnoDB;
+INSERT INTO t1 VALUES (1),(2),(3);
+BEGIN;
+SELECT * FROM t1 FOR UPDATE;
+id
+1
+2
+3
+SET DEBUG_SYNC =
+'all_locks_iterator_found_record_lock SIGNAL found WAIT_FOR resized';
+SELECT COUNT(1) FROM performance_schema.data_locks
+WHERE object_name='t1'
+     AND engine='INNODB'
+     AND lock_mode='X'
+     AND lock_data='1'
+     AND lock_status='GRANTED';
+SET DEBUG_SYNC = 'now WAIT_FOR found';
+set global innodb_adaptive_hash_index=ON;
+select @@innodb_buffer_pool_size;
+@@innodb_buffer_pool_size
+8388608
+set global innodb_buffer_pool_size = @old_innodb_buffer_pool_size*3;
+SET DEBUG_SYNC = 'now SIGNAL resized';
+COUNT(1)
+1
+DROP TABLE t1;
```

### File: `mysql-test/suite/perfschema/t/innodb_data_locks_resize-master.opt`

**Changed lines:**
```diff
+--innodb-buffer-pool-size=8M
```

### File: `mysql-test/suite/perfschema/t/innodb_data_locks_resize.test`

**Changed lines:**
```diff
+--source include/have_debug_sync.inc
+--source include/have_innodb_16k.inc
+
+# This test was useful when developing
+# Bug #29024344  QUERY ON PERFORMANCE_SCHEMA.DATA_LOCKS CAUSES REPLICATION ISSUES
+# I realize it is fragile as it depends on the hash function we use to assign
+# pages to hash table cells - the test hopes that the resizing of the buffer
+# pool will cause resizing of lock sys and further that it will map the page
+# with locks to a cell with larger id than before.
+# Feel free to entirely remove this test if it causes any trouble to maintain.
+# It did it's job already.
+
+CREATE TABLE t1 (
+  id INT PRIMARY KEY
+) ENGINE=InnoDB;
+
+INSERT INTO t1 VALUES (1),(2),(3);
+
+--connect (con1,localhost,root,,)
+  BEGIN;
+  SELECT * FROM t1 FOR UPDATE;
+  SET DEBUG_SYNC =
+     'all_locks_iterator_found_record_lock SIGNAL found WAIT_FOR resized';
+  # We expect that there should be exactly one lock of a given mode for this
+  # transaction on a particular row. However as soon as first lock is reported
+  # we will resize the lock sys causing reshuffling of the hash table used to
+  # store locks, which might confuse a buggy implementation, and cause it to
+  # report the same locks twice.
+  --send
+  SELECT COUNT(1) FROM performance_schema.data_locks
+     WHERE object_name='t1'
+     AND engine='INNODB'
+     AND lock_mode='X'
+     AND lock_data='1'
+     AND lock_status='GRANTED';
+
+--connection default
+  SET DEBUG_SYNC = 'now WAIT_FOR found';
+
+  let $wait_timeout = 180;
+  let $wait_condition =
+    SELECT SUBSTR(variable_value, 1, 34) = 'Completed resizing buffer pool at '
+    FROM performance_schema.global_status
+    WHERE LOWER(variable_name) = 'innodb_buffer_pool_resize_status';
+
+  --disable_query_log
+  set @old_innodb_buffer_pool_size = @@innodb_buffer_pool_size;
+  set @old_innodb_adaptive_hash_index = @@innodb_adaptive_hash_index;
+  --enable_query_log
+
... (truncated)
```

### File: `storage/innobase/btr/btr0cur.cc`

**Changed lines:**
```diff
-    lock_prdt_lock(block, &prdt, index, LOCK_S, LOCK_PREDICATE, cursor->thr);
+    lock_prdt_lock(block, &prdt, index, cursor->thr);
-    if (!lock_test_prdt_page_lock(trx, page_get_page_id(page))) {
+    if (lock_other_has_prdt_page_lock(trx, page_get_page_id(page))) {
```

### File: `storage/innobase/buf/buf0flu.cc`

**Changed lines:**
```diff
+#include "ut0math.h"
-    min_n = (min_n + srv_buf_pool_instances - 1) / srv_buf_pool_instances;
+    min_n = ut::div_ceil(min_n, ulint{srv_buf_pool_instances});
-    min_n = (min_n + srv_buf_pool_instances - 1) / srv_buf_pool_instances;
+    min_n = ut::div_ceil(min_n, ulint{srv_buf_pool_instances});
```

### File: `storage/innobase/data/data0data.cc`

**Changed lines:**
```diff
+#include <type_traits>
-  bitset = static_cast<Bitset *>(mem_heap_zalloc(heap, sizeof(Bitset)));
-  uint32_t alloc_size = (size == 0 ? num_v : size);
-  byte *bitmap =
-      static_cast<byte *>(mem_heap_zalloc(heap, UT_BITS_IN_BYTES(alloc_size)));
-  bitset->init(bitmap, UT_BITS_IN_BYTES(alloc_size));
+  bitset = static_cast<Bitset<> *>(mem_heap_zalloc(heap, sizeof(Bitset<>)));
+  /*TODO: why is it num_v? Shouldn't it be num_alc? Looks like copy_low assumes
+  that this->bitset points to a bitmap which is at least as large as other's
+  multi_value->bitset->size(), as it is copying bytes from it, yet the only
+  assert protection is that num_alc is larger than that. So, what's preventing
+  num_alc > multi_value->bitset->size() > num_v = bitmap_bytes? */
+  uint32_t alloc_size = UT_BITS_IN_BYTES(size == 0 ? num_v : size);
+  byte *bitmap = static_cast<byte *>(mem_heap_zalloc(heap, alloc_size));
+  ut_d(bitmap_bytes = alloc_size);
+  new (bitset) Bitset(bitmap, alloc_size);
+  static_assert(
+      std::is_trivially_destructible_v<Bitset<>>,
+      "Bitset<> must be trivially destructible in order to be able to "
+      "(de)allocate it via mem_heap_t");
-
+  /* This fragment is optional, which will be detected by reader by comparing
+  the amount of data read, to the length we will write to *old_ptr later. */
-    ut_memcpy(*ptr, m_mv_data->bitset->bitset(), bitset_len);
+    /* make sure we will not read past the buffer */
+    ut_ad(bitset_len <= m_mv_data->bitmap_bytes);
+    /* make sure we will not miss actual data */
+    ut_ad(m_mv_data->bitset->size_bytes() <= bitset_len);
+    ut_memcpy(*ptr, m_mv_data->bitset->data(), bitset_len);
-    multi_val->bitset->copy(ptr, UT_BITS_IN_BYTES(num));
+    ut_ad(num == multi_val->num_v);
+    ut_ad(UT_BITS_IN_BYTES(num) == multi_val->bitmap_bytes);
+    ut_a(UT_BITS_IN_BYTES(num) == multi_val->bitset->size_bytes());
+    multi_val->bitset->copy_from(ptr);
```

### File: `storage/innobase/dict/dict0dict.cc`

**Changed lines:**
```diff
+std::vector<table_id_t> dict_get_all_table_ids() {
+  std::vector<table_id_t> ids;
+  mutex_enter(&dict_sys->mutex);
+  ids.reserve(dict_sys->table_LRU.get_length() +
+              dict_sys->table_non_LRU.get_length());
+  for (dict_table_t *table : dict_sys->table_LRU) {
+    ids.push_back(table->id);
+  }
+  for (dict_table_t *table : dict_sys->table_non_LRU) {
+    ids.push_back(table->id);
+  }
+  mutex_exit(&dict_sys->mutex);
+  return ids;
+}
+
```

### File: `storage/innobase/dict/dict0load.cc`

**Changed lines:**
```diff
+#include "ut0math.h"
-  ulint tuple_buf[(DTUPLE_EST_ALLOC(1) + sizeof(ulint) - 1) / sizeof(ulint)];
+  ulint tuple_buf[ut::div_ceil(DTUPLE_EST_ALLOC(1), sizeof(ulint))];
```

### File: `storage/innobase/gis/gis0sea.cc`

**Changed lines:**
```diff
-      lock_prdt_lock(block, &prdt, index, LOCK_S, LOCK_PREDICATE,
-                     btr_cur->rtr_info->thr);
+      lock_prdt_lock(block, &prdt, index, btr_cur->rtr_info->thr);
```

### File: `storage/innobase/handler/ha_innopart.cc`

**Changed lines:**
```diff
-  m_sql_stat_start_parts.init(m_bitset, UT_BITS_IN_BYTES(m_tot_parts));
+  m_sql_stat_start_parts = {m_bitset, UT_BITS_IN_BYTES(m_tot_parts)};
```

### File: `storage/innobase/handler/ha_innopart.h`

**Changed lines:**
```diff
-typedef Bitset Sql_stat_start_parts;
+typedef Bitset<> Sql_stat_start_parts;
```

### File: `storage/innobase/handler/handler0alter.cc`

**Changed lines:**
```diff
-      m_sql_stat_start.set(new_part_id, false);
+      m_sql_stat_start.reset(new_part_id);
-  m_sql_stat_start.init(m_bitset, UT_BITS_IN_BYTES(m_num_new_parts));
+  m_sql_stat_start = {m_bitset, UT_BITS_IN_BYTES(m_num_new_parts)};
```

### File: `storage/innobase/handler/i_s.cc`

**Changed lines:**
```diff
-                            trx_i_s_create_lock_id(row->requested_lock_row,
+                            trx_i_s_create_lock_id(*row->requested_lock_row,
```

### File: `storage/innobase/handler/p_s.cc`

**Changed lines:**
```diff
-#include <stdlib.h>
-#include <sys/types.h>
+#include "dict0dd.h"
-#include "table.h"
-#include "trx0sys.h"
-
-#include <algorithm>
-#include <array>
-#include <limits>
-
-#include "my_io.h"
-  - Take all necessary locks
-  - Resume the scan on innodb internal locks, for a range containing at most
-    RANGE transactions
-  - Report all the records of transactions in the range to the p_s
-  - Release all the locks taken
+  - As lock sys data structures are sharded with each shard having own latch, we
+    inspect the shards one by one to avoid latching whole lock system
+  - We first process table locks, then record locks
+  - Table locks are processed one table at a time
+  - Record locks are processed one internal hash table bucket at a time
-    by the number of transactions processed in each range.
+    by the number of locks in each bucket and on each table.
-    by the number of records in each range
+    by the number of locks in each bucket and on each table.
-  - As the trx_sys->rw_trx_list and trx_sys->mysql_trx_list lists we iterate
-    over are in constant flux (transactions can start or end, when we don't hold
-    trx_sys->mutex), and the lists aren't sorted by id nor by address, we can't
-    use position within the list, nor pointer to trx, nor trx->id, as a
-    "persistent cursor". Instead we use trx_immutable_id(trx) to map them to
-    space of natural numbers, and divide that space into ranges, so that each
-    range contains RANGE transactions (except for the last which can have less).
-  - The overall scan complexity is O(N/RANGE)*N*lg(RANGE), as there will be at
-    most (N/RANGE) ranges, and establishing where each range ends requires
-    O(Nlg(RANGE)) operations. It could be O(N) if we used n_th_element, but that
-    would require a Omega(N) memory, so instead we use a heap of size O(RANGE)
-    to figure out the RANGE-th smallest not yet processed transaction. Each
-    operation on this heap takes O(lg(RANGE)) and in worst case we need O(N) of
-    them. In practice, if the sequence is random, the number of operations on
-    the heap is expected to be sum(RANGE/i)=O(RANGE*lg(N)) as i-th element of
-    the sequence has roughly RANGE/i chance of being among the RANGE smallest
-    so far. So the total expected time for random sequences is around
-    (N/RANGE)*(N+RANGE*lg(N)*lg(RANGE)) which is O(N^2/RANGE + Nlg(N)lg(RANGE)).
-    This is still technically O(N^2), but as the RANGE is 256, in practice it
-    should be reasonable. For example with N = 10,000 transactions, there are 40
-    batches at the trx list, where each batch reports (up to) 256 trx, with the
-    trx locks. The total number of operations on the list is 400 thousands plus
-    some number of operations on the heap, which we expect to be ~160 thousands
-    and each takes ~8 steps within the heap.
+
... (truncated)
```

### File: `storage/innobase/include/data0data.h`

**Changed lines:**
```diff
-  Bitset *bitset;
+  Bitset<> *bitset;
+
+#ifdef UNIV_DEBUG
+  /** The size of bitmap buffer in bytes. The bitset might point into
+  some prefix of it, and be later made shorter or longer, but not longer
+  than this length of underlying buffer. */
+  size_t bitmap_bytes{};
+#endif
-      *bitset = *multi_value->bitset;
+      ut_ad(multi_value->bitset->size_bytes() <= bitmap_bytes);
+      /* adjust the size to match that of multi_value, but keep pointing to the
+      old buffer */
+      *bitset = Bitset<>(bitset->data(), multi_value->bitset->size_bytes());
+      /* copy the actual data into the buffer from multi_value's buffer */
+      bitset->copy_from(multi_value->bitset->data());
```

### File: `storage/innobase/include/dict0dd.h`

**Changed lines:**
```diff
+This function does NOT move the table to the front of MRU, because currently it
+is called in contexts where we don't really mean to "use" the table, and believe
+that it would actually hurt performance if we moved it to the front, such as:
+1. The table would be evicted soon anyway.
+2. A batch of FTS tables would be opened from background thread,
+   and it is not proper to move these tables to mru.
+3. All tables in memory will be accessed sequentially, so it is useless to move.
```

### File: `storage/innobase/include/dict0dd.ic`

**Changed lines:**
```diff
-/** Returns a cached table object based on table id.
-@param[in]      table_id        table id
-@param[in]      dict_locked     true=data dictionary locked
-@return table, NULL if does not exist */
-    if (table->can_be_evicted) {
-      dict_move_to_mru(table);
-    }
-
```

### File: `storage/innobase/include/dict0dict.h`

**Changed lines:**
```diff
+/** Gathers ids of all tables in cache at the moment.
+@return ids of all tables */
+std::vector<table_id_t> dict_get_all_table_ids();
+
```

### File: `storage/innobase/include/hash0hash.h`

**Changed lines:**
```diff
-                                         hash_table_t *table);
+                                         hash_table_t const *table);
-static inline size_t hash_get_n_cells(hash_table_t *table); /*!< in: table */
+static inline size_t hash_get_n_cells(
+    hash_table_t const *table); /*!< in: table */
-  size_t get_n_cells() { return n_cells.load(std::memory_order_relaxed); }
+  size_t get_n_cells() const { return n_cells.load(std::memory_order_relaxed); }
-  const ut::fast_modulo_t get_n_cells_fast_modulo() {
+  const ut::fast_modulo_t get_n_cells_fast_modulo() const {
```

### File: `storage/innobase/include/hash0hash.ic`

**Changed lines:**
```diff
-static inline size_t hash_get_n_cells(hash_table_t *table) {
+static inline size_t hash_get_n_cells(hash_table_t const *table) {
-                                         hash_table_t *table) {
+                                         hash_table_t const *table) {
```

### File: `storage/innobase/include/lock0guards.h`

**Changed lines:**
```diff
+  explicit Shard_naked_latch_guard(ut::Location location,
+                                   hash_table_t *hash_table, uint64_t cell_id);
+
```

### File: `storage/innobase/include/lock0iter.h`

**Changed lines:**
```diff
+#include "dict0types.h"
+namespace locksys {
+/** Calls visitor for each lock_t object which is a reason that wait_lock has to
+wait. It is assumed that the wait_lock is waiting, and the caller has latched
+the shard which contains the wait_lock
+@param[in]  wait_lock   the waiting lock
+@param[in]  visitor     a function to be called for each lock, s.t.
+                        locksys::has_to_wait(wait_lock, lock) is true.
+                        To stop iteration the visitor can return true, in which
+                        case the lock for which it happened will be returned.
+@return the first lock for which visitor returned true (in which case the search
+ends) or nullptr if visitor never returned true (so all waiters were visited).*/
+// TODO: this should use ut0function_reference.h or std::function_ref
+const lock_t *find_blockers(const lock_t &wait_lock,
+                            std::function<bool(const lock_t &)> visitor);
+}  // namespace locksys
+/** Iterates over all locks in the lock sys in a manner which guarantees that
+all locks from the same lock queue are processed in a single critical section.*/
+class All_locks_iterator {
+ public:
+  /** Processes a batch of one or more non-empty lock queues, calling the
+  provided function f for each lock in the queue, making sure that the queue is
+  not being modified during processing it.
+  Please note, that this means that the locks from a single lock queue visited
+  by f() present a consistent snapshot of this queue, however locks which reside
+  in different queues, may be inconsistent with each other, as they are observed
+  at different "times".
+  Also, this iterator does not guarantee reporting all locks in case the
+  lock-sys is being resized in parallel by lock_sys_resize() - resizing causes
+  the iterator to stop processing to avoid double-reporting.
+  @return true iff the iterator is done, and calling it again will not provide
+  any further results */
+  bool iterate_over_next_batch(
+      const std::function<void(const lock_t &lock)> &f);
-struct lock_queue_iterator_t {
-  const lock_t *current_lock;
-  /* In case this is a record lock queue (not table lock queue)
-  then bit_no is the record number within the heap in which the
-  record is stored. */
-  ulint bit_no;
-};
+ private:
+  /** This iterator moves through the following stages, where the move to next
+  stage occurs when all locks from previous stage were reported. */
+  enum class stage_t {
+    /** iterator was just created (which does not cost much) */
+    NOT_STARTED,
+    /** iterating over LOCK_TABLE locks for tables from m_table_ids */
+    TABLE_LOCKS,
+    /** iterating over LOCK_PRDT_PAGE in lock_sys->prdt_page_hash */
... (truncated)
```

### File: `storage/innobase/include/lock0latches.h`

**Changed lines:**
```diff
+ public:
+ private:
+
+    /**
+    Returns the mutex which (together with the global latch) protects the page
+    shard which contains record locks from given cell of hash tables.
+    @param[in]    cell_id    The cell_id of the hash table
+    @return The mutex responsible for the shard containing the page
+    */
+    Lock_mutex &get_mutex(const uint64_t cell_id);
```

### File: `storage/innobase/include/lock0lock.h`

**Changed lines:**
```diff
+#include "ut0sharded_bitset.h"
-/** Get the lock hash table */
-static inline hash_table_t *lock_hash_get(ulint mode); /*!< in: lock mode */
-
-/** Gets the immutable id of the transaction owning a lock
-@param[in]  lock   A lock of the transaction we are interested in
-@return the transaction's immutable id */
-uint64_t lock_get_trx_immutable_id(const lock_t *lock);
-
-/** Gets the immutable id of this lock.
-@param[in]  lock   The lock we are interested in
-@return The lock's immutable id */
-uint64_t lock_get_immutable_id(const lock_t *lock);
-
-/** Get the first lock of a trx lock list.
-@param[in]      trx_lock        the trx lock
-@return The first lock
-*/
-const lock_t *lock_get_first_trx_locks(const trx_lock_t *trx_lock);
-
-/** Get the next lock of a trx lock list.
-@param[in]      lock    the current lock
-@return The next lock
-*/
-const lock_t *lock_get_next_trx_locks(const lock_t *lock);
-
+/** A hashmap used by lock sys, to organize locks by page (block), so that
+it is easy to maintain a list of all locks related to a given page by
+append(lock,..), prepend(lock,..), erase(lock,..), move_to_front(lock,...)
+while also providing ability to iterate over all locks related for a given
+page in that order.
+
+The hash has a configurable number of cells, and handles conflicts by using
+a singly linked list for each cell - locks related to same page are guaranteed
+to hash to the same cell. This detail is exposed because, for performance
+reasons you might want to resize(n) it, or inspect all locks from a given
+cell with find_in_cell(cell_id, visitor), or find a next non-empty cell with
+find_set_in_this_shard(..), or cell to which a given hash_value is mapped
+with get_cell_id(hash_value).
+*/
+struct Locks_hashtable {
+  using Cells_in_use = ut::Sharded_bitset<locksys::Latches::SHARDS_COUNT>;
+  Locks_hashtable(size_t n_cells)
+      : ht(ut::make_unique<hash_table_t>(n_cells)),
+        cells_in_use(ht->get_n_cells(),
+                     ut::make_psi_memory_key(mem_key_lock_sys)) {}
+
+  void append(lock_t *lock, uint64_t hash_value);
+  void prepend(lock_t *lock, uint64_t hash_value);
+  void erase(lock_t *lock, uint64_t hash_value);
... (truncated)
```

### File: `storage/innobase/include/lock0lock.ic`

**Changed lines:**
```diff
-static inline hash_table_t *lock_hash_get(ulint mode) /*!< in: lock mode */
+static inline Locks_hashtable &lock_hash_get(ulint mode) /*!< in: lock mode */
-    return (lock_sys->prdt_hash);
+    return lock_sys->prdt_hash;
-    return (lock_sys->prdt_page_hash);
+    return lock_sys->prdt_page_hash;
-    return (lock_sys->rec_hash);
+    return lock_sys->rec_hash;
```

### File: `storage/innobase/include/lock0prdt.h`

**Changed lines:**
```diff
-/** Acquire a predicate lock on a block
- @return DB_SUCCESS, DB_SUCCESS_LOCKED_REC, DB_LOCK_WAIT, or DB_DEADLOCK */
-dberr_t lock_prdt_lock(buf_block_t *block,  /*!< in/out: buffer block of rec */
-                       lock_prdt_t *prdt,   /*!< in: Predicate for the lock */
-                       dict_index_t *index, /*!< in: secondary index */
-                       enum lock_mode mode, /*!< in: mode of the lock which
-                                            the read cursor should set on
-                                            records: LOCK_S or LOCK_X; the
-                                            latter is possible in
-                                            SELECT FOR UPDATE */
-                       ulint type_mode,
-                       /*!< in: LOCK_PREDICATE or LOCK_PRDT_PAGE */
-                       que_thr_t *thr); /*!< in: query thread
-                                       (can be NULL if BTR_NO_LOCKING_FLAG) */
+/** Acquires LOCK_S | LOCK_PREDICATE on a block. Always succeeds, because it
+never has to wait, because their only purpose is to block conflicting
+LOCK_X | LOCK_PREDICATE | LOCK_INSERT_INTENTION into the locked area.
+(In other words they are conceptually similar to gap locks in regular indexes,
+which also never have to wait for similar reasons)
+@param[in]  block   Buffer block containing the rec
+@param[in]  prdt    Predicate for the lock
+@param[in]  index   Secondary index containing the block
+@param[in]  thr     The query thread requesting the lock */
+void lock_prdt_lock(buf_block_t *block, lock_prdt_t *prdt, dict_index_t *index,
+                    que_thr_t *thr);
-/** Check whether there are no R-tree Page locks on a page by other transactions
+/** Check whether there are R-tree Page locks on a page by other transactions
-@retval true    if there is no lock
-@retval false   if some transaction other than trx holds a page lock */
-bool lock_test_prdt_page_lock(const trx_t *trx, const page_id_t &page_id);
+@retval false   if there is no lock
+@retval true    if some transaction other than trx holds a page lock */
+bool lock_other_has_prdt_page_lock(const trx_t *trx, const page_id_t &page_id);
-                                      hash_table_t *lock_hash);
+                                      struct Locks_hashtable &lock_hash);
```

### File: `storage/innobase/include/lock0priv.h`

**Changed lines:**
```diff
+#include "ut0bitset.h"
-  hash_table_t *hash_table() const { return (lock_hash_get(type_mode)); }
+  Locks_hashtable &hash_table() const { return lock_hash_get(type_mode); }
+  /** @overload */
+  Bitset<const byte> bitset() const {
+    ut_ad(is_record_lock());
+    static_assert(alignof(uint64_t) <= alignof(lock_t),
+                  "lock_t and thus the bitmap after lock_t should be aligned "
+                  "for efficient 64-bit access");
+    const byte *bitmap = (const byte *)&this[1];
+    /* static_assert verified the theory, but the actual allocation algorithm
+    used could assign a wrong address in practice */
+    ut_ad(reinterpret_cast<uintptr_t>(bitmap) % 8 == 0);
+    ut_ad(rec_lock.n_bits % 8 == 0);
+    return {bitmap, rec_lock.n_bits / 8};
+  }
+  /** Gets access to the LOCK_REC's bitmap, which indicates heap_no-s, which are
+  the subject of this lock request. This should be used directly only in the
+  lock-sys code. Use lock_rec_bitmap_reset(), lock_rec_reset_nth_bit(),
+  lock_rec_set_nth_bit(), and lock_rec_get_nth_bit() wrappers instead. In
+  particular this bitset might be shorter than actual number of heap_no-s on the
+  page! */
+  Bitset<byte> bitset() {
+    auto immutable = const_cast<const ib_lock_t *>(this)->bitset();
+    return {const_cast<byte *>(immutable.data()), immutable.size_bytes()};
+  }
+};
+
+struct TableLockGetNode {
+  /** Functor for accessing the embedded node within a table lock. */
+  static const ut_list_node<lock_t> &get_node(const lock_t &lock) {
+    return lock.tab_lock.locks;
+  }
-/** Gets the previous record lock set on a record.
- @return previous lock on the same record, NULL if none exists */
-const lock_t *lock_rec_get_prev(
-    const lock_t *in_lock, /*!< in: record lock */
-    ulint heap_no);        /*!< in: heap number of the record */
-
-/** Gets the first or next record lock on a page.
- @return next lock, NULL if none exists */
-static inline const lock_t *lock_rec_get_next_on_page_const(
-    const lock_t *lock); /*!< in: a record lock */
-
-/** Gets the first or next record lock on a page.
- @return next lock, NULL if none exists */
-static inline lock_t *lock_rec_get_next_on_page(
-    lock_t *lock); /*!< in: a record lock */
-
-/** Gets the first record lock on a page, where the page is identified by its
... (truncated)
```

### File: `storage/innobase/include/lock0priv.ic`

**Changed lines:**
```diff
-  ulint byte_index;
-  ulint bit_index;
-
-  ut_ad(lock_get_type_low(lock) == LOCK_REC);
-  ut_ad(i < lock->rec_lock.n_bits);
-
-  byte_index = i / 8;
-  bit_index = i % 8;
-  byte *const the_byte = ((byte *)&lock[1]) + byte_index;
-  ut_ad(!(*the_byte & (1 << bit_index)));
-  *the_byte |= 1 << bit_index;
-
+  auto bitset = lock->bitset();
+  ut_ad(!bitset.test(i));
+  bitset.set(i);
-/** Gets the first or next record lock on a page.
- @return        next lock, NULL if none exists */
-static inline lock_t *lock_rec_get_next_on_page(
-    lock_t *lock) /*!< in: a record lock */
-{
-  return ((lock_t *)lock_rec_get_next_on_page_const(lock));
-}
-
-static inline lock_t *lock_rec_get_first_on_page_addr(
-    hash_table_t *lock_hash, const page_id_t &page_id) {
-  ut_ad(locksys::owns_page_shard(page_id));
-
-  for (lock_t *lock = static_cast<lock_t *>(hash_get_first(
-           lock_hash,
-           hash_calc_cell_id(lock_rec_hash_value(page_id), lock_hash)));
-       lock != nullptr;
-       lock = static_cast<lock_t *>(HASH_GET_NEXT(hash, lock))) {
-    if (page_id == lock->rec_lock.page_id) {
-      return (lock);
-    }
-  }
-
-  return (nullptr);
-}
-
-/** Gets the first record lock on a page, where the page is identified by a
- pointer to it.
- @return        first lock, NULL if none exists */
-static inline lock_t *lock_rec_get_first_on_page(
-    hash_table_t *lock_hash,  /*!< in: lock hash table */
-    const buf_block_t *block) /*!< in: buffer block */
-{
-  return lock_rec_get_first_on_page_addr(lock_hash, block->page.id);
-}
-
... (truncated)
```

### File: `storage/innobase/include/lock0types.h`

**Changed lines:**
```diff
+#include "trx0types.h"
+
+
+/** Used to represent locks requests uniquely over time.
+Please note that in case of LOCK_REC there might be actually multiple
+"sub-requests" for many different heap_no associated with the same lock_t object
+which we ignore here and use same guid for all of them.
+Also, the lock mode and status and other properties of the lock can change over
+time and/or represent more than one actual request. This is also ignored here.
+What we try to achieve is some way to identify lock_t struct such that:
+(1) we can serialize and deserialize it
+(2) we don't have to be afraid of dangling pointers
+(3) if the same lock_t gets deallocated and then allocated again, or otherwise
+reused by a different transaction, we will have a different guid for it. Note,
+that a single transaction never dealloactes a lock_t and allocates it again, as
+all deallocations happen during commit (lock_trx_release_locks). */
+struct lock_guid_t {
+  /** The guid of lock->trx. Used to identify ABA problems when the same lock_t
+  struct gets reused by a new transaction. */
+  trx_guid_t m_trx_guid{};
+
+  /** Id of the lock_t struct such that it does not change over time, and two
+  different lock_t structs never have the same id. However it may happen that
+  two "different" locks at different points in time actually reuse the same
+  lock_t struct and thus have the same immutable id - this is why we also store
+  the transaction's guid */
+  uint64_t m_immutable_id{};
+
+  /** Initializes the lock_guid_t object to a value which doesn't match any real
+  lock. */
+  lock_guid_t() = default;
+
+  /** Initializes lock_guid_t with data uniquely identifying the lock request(s)
+  represented by lock_t object.
+  @param[in]  lock   the object representing the lock request(s) */
+  lock_guid_t(const lock_t &lock);
+
+  /** Checks if two guids represent the same lock (conceptually):
+  they represent the same lock_t struct in memory and it was not reused.
+  @param[in]  rhs   another guid to compare against
+  @return true iff the two guids are equal and thus represent same lock*/
+  bool operator==(const lock_guid_t &rhs) const {
+    return m_trx_guid == rhs.m_trx_guid && m_immutable_id == rhs.m_immutable_id;
+  }
+
+  /** Checks if two guids represent two different locks (conceptually):
+  they represent two different lock_t structs in memory or struct was reused.
+  @param[in]  rhs   another guid to compare against
+  @return true iff the two guids are different and thus represent different
+  locks */
... (truncated)
```

### File: `storage/innobase/include/os0thread.h`

**Changed lines:**
```diff
+#include "ut0math.h"
-      (sizeof(T_thing) + sizeof(T_digit) - 1) / sizeof(T_digit);
+      ut::div_ceil(sizeof(T_thing), sizeof(T_digit));
```

### File: `storage/innobase/include/rem0rec.h`

**Changed lines:**
```diff
-/** The following function is used to get the order number of an old-style
-record in the heap of the index page.
-@param[in]      rec     physical record
-@return heap order number */
-[[nodiscard]] static inline ulint rec_get_heap_no_old(const rec_t *rec);
-
-/** The following function is used to get the order number of a new-style
-record in the heap of the index page.
-@param[in]      rec     physical record
-@return heap order number */
-[[nodiscard]] static inline ulint rec_get_heap_no_new(const rec_t *rec);
-
```

### File: `storage/innobase/include/rem0rec.ic`

**Changed lines:**
```diff
-static inline ulint rec_get_heap_no_old(
+[[nodiscard]] static inline uint16_t rec_get_heap_no_old(
-static inline ulint rec_get_heap_no_new(
+[[nodiscard]] static inline uint16_t rec_get_heap_no_new(
```

### File: `storage/innobase/include/srv0mon.h`

**Changed lines:**
```diff
+#include <bitset>
-/** Number of bit in a ulint datatype */
-#define NUM_BITS_ULINT (sizeof(ulint) * CHAR_BIT)
-extern ulint
-    monitor_set_tbl[(NUM_MONITOR + NUM_BITS_ULINT - 1) / NUM_BITS_ULINT];
+extern std::bitset<NUM_MONITOR> monitor_set_tbl;
-#define MONITOR_ON(monitor)                     \
-  (monitor_set_tbl[monitor / NUM_BITS_ULINT] |= \
-   ((ulint)1 << (monitor % NUM_BITS_ULINT)))
+#define MONITOR_ON(monitor) monitor_set_tbl.set(monitor)
-#define MONITOR_OFF(monitor)                    \
-  (monitor_set_tbl[monitor / NUM_BITS_ULINT] &= \
-   ~((ulint)1 << (monitor % NUM_BITS_ULINT)))
+#define MONITOR_OFF(monitor) monitor_set_tbl.reset(monitor)
-#define MONITOR_IS_ON(monitor)                 \
-  (monitor_set_tbl[monitor / NUM_BITS_ULINT] & \
-   ((ulint)1 << (monitor % NUM_BITS_ULINT)))
+#define MONITOR_IS_ON(monitor) monitor_set_tbl.test(monitor)
```

### File: `storage/innobase/include/trx0i_s.h`

**Changed lines:**
```diff
-  uint64_t lock_trx_immutable_id; /*!< transaction address as integer. We need
-                          an id which is unique and does not change over time.
-                          Unfortunately trx->id is initially equal to 0 for
-                          all trxs which still appear to be read only, and it
-                          changes to non-zero, once trx needs to perform write.
-                          For this reason trx->id is not good enough for our
-                          purpose. */
-  uint64_t lock_immutable_id; /*!< lock address as integer. We need to identify
-                      the lock in unique way. Specifying space, page and heap_no
-                      and trx is not enough, because there could be locks with
-                      different modes. Using mode as part of id is not good,
-                      because we sometimes change the mode of the lock (for
-                      example when granting the lock we drop LOCK_WAITING flag
-                      and in lock_trx_release_read_locks we add LOCK_REC_NOT_GAP
-                      flag). The only permanent thing is then the address.
-                      We use both lock_immutable_id and lock_trx_immutable_id
-                      even though lock_immutable_id is unique, because we need
-                      to be able to locate the row in PERFORMANCE_SCHEMA based
-                      on the id, and we need a way to verify that the
-                      lock_immutable_id is safe to dereference. Simplest way to
-                      do that is to check that trx still has the lock on its
-                      list of locks.     */
+  /** The unique identifier of this lock, which does not change over time for a
+  single lock request and no two lock requests ever have the same guid. */
+  lock_guid_t lock_guid;
-"%lu:%lu:%lu:%lu:%lu" -> 20*5+4 chars */
-constexpr uint32_t TRX_I_S_LOCK_ID_MAX_LEN = 20 * 5 + 4;
+"%lu:%lu:%lu:%lu:%lu:%lu" -> 20*6+5 chars */
+constexpr uint32_t TRX_I_S_LOCK_ID_MAX_LEN = 20 * 6 + 5;
+ @param[in]     row
+                    The description of the lock sufficient to populate a row
+ @param[out]    lock_id
+                    The buffer to store the resulting lock_id
+ @param[in]     lock_id_size
+                    The size of the lock_id buffer
-char *trx_i_s_create_lock_id(
-    const i_s_locks_row_t *row, /*!< in: innodb_locks row */
-    char *lock_id,              /*!< out: resulting lock_id */
-    ulint lock_id_size);        /*!< in: size of the lock id
-                          buffer */
+char *trx_i_s_create_lock_id(const i_s_locks_row_t &row, char *lock_id,
+                             size_t lock_id_size);
```

### File: `storage/innobase/include/trx0trx.h`

**Changed lines:**
```diff
-/** Provides an id of the transaction which does not change over time.
-Contrast this with trx->id and trx_get_id_for_print(trx) which change value once
-a transaction can no longer be treated as read-only and becomes read-write.
-@param[in]  trx   The transaction for which you want an immutable id
-@return the transaction's immutable id */
-static inline uint64_t trx_immutable_id(const trx_t *trx) {
-  return (uint64_t{reinterpret_cast<uintptr_t>(trx)});
-}
-
```

### File: `storage/innobase/include/trx0types.h`

**Changed lines:**
```diff
+/** Used to identify trx uniquely over time */
+struct trx_guid_t {
+  /** The immutable id of trx_t object - if you have a pointer to trx_t then we
+  guarantee that immutable id of it will not change over time. Also there are
+  never two trx_t objects at the same time with same immutable id. However it
+  may happen that two different transactions that do not occur at the same time
+  reuse the same trx_t and thus have same immutable id. Use m_version to detect
+  this situation. */
+  uint64_t m_immutable_id{};
+
+  /** As trx_t objects and thus immutable ids can be reused we need also trx's
+  version, which is incremented each time trx_t object gets reused. */
+  uint64_t m_version{};
+
+  /** Initializes trx_guid_t object to a value which doesn't match any real
+  transaction. */
+  trx_guid_t() = default;
+
+  /** Initializes trx_guid_t with data uniquely identifying the transaction
+  represented by trx_t object.
+  @param[in]  trx   the object representing the transaction */
+  trx_guid_t(const trx_t &trx);
+
+  /** Checks if two guids represent the same transaction:
+  they refer to the same trx_t struct and it was not reused meanwhile.
+  @param[in]  rhs   another guid to compare against
+  @return true iff the two guids are equal and thus represent same transaction*/
+  bool operator==(const trx_guid_t &rhs) const {
+    return m_immutable_id == rhs.m_immutable_id && m_version == rhs.m_version;
+  }
+
+  /** Checks if the instance is non-empty, i.e. was not default-constructed,
+  but rather initialized to correspond to a real trx_t.
+  @return true iff this guid was initialized to match a real transaction */
+  operator bool() const { return m_immutable_id != 0; }
+};
+
```

### File: `storage/innobase/include/univ.i`

**Changed lines:**
```diff
-#define UNIV_DEBUG_LOCK_VALIDATE   /* Enable                       \
-                                   ut_ad(lock_rec_validate_page()) \
+#define UNIV_DEBUG_LOCK_VALIDATE   /* Enable                      \
+                                   ut_d(lock_rec_validate_page()) \
```

### File: `storage/innobase/include/ut0bitset.h`

**Changed lines:**
```diff
-
-/** A simple bitset wrapper class, whose size can be specified
-after the object has been defined */
+#include <cstdint>
+#include <cstring>
+#include <limits>
+#include "univ.i"
+#include "ut0dbg.h"
+#include "ut0math.h"
+
+/** A simple bitset wrapper class, which lets you access an existing range of
+bytes (not owned by it!) as if it was a <tt>std::bitset</tt> or
+<tt>std::vector<bool></tt>.
+NOTE: Because it is a wrapper, its semantics are similar to <tt>std::span</tt>.
+For example <tt>const Bitset<></tt> can still let someone modify the bits via
+<tt>set()</tt> or <tt>reset()</tt>. If you want to prevent someone from editing
+the buffer, you'd need <tt>Bitset&lt;const byte></tt>. For same reason,
+<tt>bitset1=bitset2</tt> will just repoint <tt>bitset1</tt> to the same range of
+bytes as <tt>bitset2</tt> without copying any bits. If you want to copy the bits
+use <tt>bitset1.copy_from(bitset2.bitset())</tt> instead. */
+template <typename B = byte>
+  static_assert(std::is_same_v<std::decay_t<B>, byte>,
+                "Bitset<B> requires B to be a byte or const byte");
+
-  Bitset() : m_bitset(nullptr), m_size(0) {}
-
-  /** Destructor */
-  ~Bitset() = default;
-
-  /** Initialize the bitset with a byte array and size
-  @param[in]    bitset  byte array for this bitset
-  @param[in]    size   size of the byte array */
-  void init(byte *bitset, size_t size) {
-    m_bitset = bitset;
-    m_size = size;
-    m_capacity = size;
+  Bitset() : m_data{nullptr}, m_size_bytes{} {}
+  Bitset(B *data, size_t size_bytes) : m_data{data}, m_size_bytes{size_bytes} {}
+
+  /** Returns a wrapper around [pos,pos+len) fragment of the buffer, where pos
+  and len are measured in bytes
+  @param[in]    byte_offset   position of first byte of selected slice
+  @param[in]    bytes_count   length of the slice in bytes
+  @return Bitset wrapping the sub-array */
+  Bitset bytes_subspan(size_t byte_offset, size_t bytes_count) const {
+    ut_ad(byte_offset + bytes_count <= m_size_bytes);
+    return Bitset(m_data + byte_offset, bytes_count);
+  }
+  /** Returns a wrapper around fragment of the buffer starting at pos, where pos
+  is measured in bytes
... (truncated)
```

### File: `storage/innobase/include/ut0math.h`

**Changed lines:**
```diff
+/** Portable replacement for std::countr_zero(uint64_t) from C++20
+@param x  the number you wish to count least significant zeros of
+@return number of least significant zeros, which can be between 0 and 64
+inclusive. */
+static inline int countr_zero(uint64_t x) {
+  /*  ~  changes trailing 0s to 1s, and the least significant 1 to 0
+     +1  causes 1s to flip to 0s again, but carry over changes 0 to 1
+     x&  will not match anywhere except that least significant 1
+  Note: it could be entirely missing if x==0, which is fine. */
+  x &= ~x + 1;
+  /* The bit sequence of this constant is such, that each 6-bit window
+  of it (with wrap-around) is different. It is an Euler's cycle in the
+  graph with 32 5-bit nodes, and 64 1-bit edges, found by:
+     void dfs(int n){
+       for(int i=0;i<2;++i){
+         if(!passed[n][i]){
+           passed[n][i]=true;
+           dfs(((n<<1)|i)&31); // add i to node label, drop highest bit
+           backtrack.push_back(i); // edge label
+         }
+       }
+     }
+  Of all rotations of such cycle we pick starting with 6 zeros. This
+  way each shift of this constant has a different topmost 6 bits. */
+  constexpr uint64_t de_brujin_sequence = 151050438420815295u;
+  /* should fit one cache line in data section */
+  constexpr static uint8_t ans[64] = {
+      0,  1,  2,  7,  3,  13, 8,  19, 4,  25, 14, 28, 9,  34, 20, 40,
+      5,  17, 26, 38, 15, 46, 29, 48, 10, 31, 35, 54, 21, 50, 41, 57,
+      63, 6,  12, 18, 24, 27, 33, 39, 16, 37, 45, 47, 30, 53, 49, 56,
+      62, 11, 23, 32, 36, 44, 52, 55, 61, 22, 43, 51, 60, 42, 59, 58,
+  };
+  return x == 0 ? 64 : ans[(x * de_brujin_sequence >> (64 - 6)) & 63];
+}
+
+/** Computes the result of division rounded towards positive infinity.
+@param[in] numerator     The number you want to be divided
+@param[in] denominator   The number you want to divide by
+@return ceil(numerator/denominator). */
+template <typename T>
+constexpr T div_ceil(T numerator, T denominator) {
+  static_assert(std::is_integral_v<T>, "div_ceil<T> needs integral T");
+  /* see https://gist.github.com/Eisenwave/2a7d7a4e74e99bbb513984107a6c63ef
+  for list of common pitfalls, and this beautiful solution which compiles to
+  - branchless code with one division operation for unsigned ints,
+  - branchless (but longer) code with one division operation for signed ints,
+  - branchless code with just shifts and adds for constant d=constexpr 2^k,
+  - branchless code with multiplication instead of division for constexpr d
+  All that correctly handling negative numerators, denominators, and values
+  close to or equal to the max() or min(). */
... (truncated)
```

### File: `storage/innobase/include/ut0new.h`

**Changed lines:**
```diff
+extern PSI_memory_key mem_key_lock_sys;
```

### File: `storage/innobase/include/ut0sharded_bitset.h`

**Changed lines:**
```diff
+/*****************************************************************************
+
+Copyright (c) 2023, 2024, Oracle and/or its affiliates.
+
+This program is free software; you can redistribute it and/or modify it under
+the terms of the GNU General Public License, version 2.0, as published by the
+Free Software Foundation.
+
+This program is also distributed with certain software (including but not
+limited to OpenSSL) that is licensed under separate terms, as designated in a
+particular file or component or in included license documentation. The authors
+of MySQL hereby grant you an additional permission to link the program and
+your derivative works with the separately licensed software that they have
+included with MySQL.
+
+This program is distributed in the hope that it will be useful, but WITHOUT
+ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
+FOR A PARTICULAR PURPOSE. See the GNU General Public License, version 2.0,
+for more details.
+
+You should have received a copy of the GNU General Public License along with
+this program; if not, write to the Free Software Foundation, Inc.,
+51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA
+
+*****************************************************************************/
+#pragma once
+#include <cstdint>
+#include <limits>
+#include "ut0bitset.h"
+#include "ut0new.h"
+namespace ut {
+/** A Sharded_bitset<SHARDS_COUNT>(n) is like a bitset<n> in that it represents
+a vector of n bits, which can be set(pos) or reset(pos) for 0<=pos<n.
+One difference is that the size n is specified at runtime via constructor.
+The other difference is that SHARDS_COUNT specifies sharding policy used and
+enforced by the caller:
+
+    shard_id = pos % SHARDS_COUNT
+
+which is then respected by this class, by ensuring no data-race is possible, as
+long as the caller ensures concurrent calls for two different pos from same
+shard are not possible. For example, if one thread calls set(pos1) and another
+calls set(pos2) in parallel, then it is fine, as long as
+
+    pos1 % SHARDS_COUNT != pos2 % SHARDS_COUNT
+
+This is the main reason to prefer this data structure to bitset, which doesn't
+give you such guarantee as bit from different shards can be in the same word.
+Another reason to use this data structure is because it has a very fast
+implementation of find_set_in_this_shard(pos) which finds smallest
... (truncated)
```

### File: `storage/innobase/lock/lock0guards.cc`

**Changed lines:**
```diff
+// Please note, that the hash_table argument is ignored, but differentiates this
+// overload from the one for table_id_t which is uint64_t as well.
+Shard_naked_latch_guard::Shard_naked_latch_guard(ut::Location location,
+                                                 hash_table_t *,
+                                                 uint64_t cell_id)
+    : Shard_naked_latch_guard{
+          location, lock_sys->latches.page_shards.get_mutex(cell_id)} {}
+
```

### File: `storage/innobase/lock/lock0iter.cc`

**Changed lines:**
```diff
-#include <stddef.h>
-
-#include "dict0mem.h"
+
+#include "dict0dd.h"
-/** Initialize lock queue iterator so that it starts to iterate from
- "lock". bit_no specifies the record number within the heap where the
- record is stored. It can be undefined (ULINT_UNDEFINED) in two cases:
- 1. If the lock is a table lock, thus we have a table lock queue;
- 2. If the lock is a record lock and it is a wait lock. In this case
-    bit_no is calculated in this function by using
-    lock_rec_find_set_bit(). There is exactly one bit set in the bitmap
-    of a wait lock. */
-void lock_queue_iterator_reset(
-    lock_queue_iterator_t *iter, /*!< out: iterator */
-    const lock_t *lock,          /*!< in: lock to start from */
-    ulint bit_no)                /*!< in: record number in the
-                                 heap */
-{
-  ut_ad(lock != nullptr);
-  ut_ad(locksys::owns_lock_shard(lock));
-
-  iter->current_lock = lock;
-
-  if (bit_no != ULINT_UNDEFINED) {
-    iter->bit_no = bit_no;
-  } else {
-    switch (lock_get_type_low(lock)) {
-      case LOCK_TABLE:
-        iter->bit_no = ULINT_UNDEFINED;
+template <typename F>
+bool All_locks_iterator::iterate_over_current_table(F &&f) {
+  if (m_table_ids.size() == m_bucket_id) {
+    return false;
+  }
+  ut_ad(m_bucket_id < m_table_ids.size());
+  const table_id_t table_id = m_table_ids[m_bucket_id];
+  dict_table_t *table = dd_table_open_on_id_in_mem(table_id, false);
+  if (table != nullptr) {
+    {
+      locksys::Shard_latch_guard table_latch_guard{UT_LOCATION_HERE, *table};
+      for (lock_t *lock : table->locks) {
+        std::forward<F>(f)(*lock);
+      }
+    }
+    dd_table_close(table, nullptr, nullptr, false);
+  }
+  m_bucket_id++;
+  return true;
+}
... (truncated)
```

### File: `storage/innobase/lock/lock0latches.cc`

**Changed lines:**
```diff
-  ut_ad(lock_sys->rec_hash->get_n_cells() ==
-        lock_sys->prdt_hash->get_n_cells());
-  ut_ad(lock_sys->rec_hash->get_n_cells() ==
-        lock_sys->prdt_page_hash->get_n_cells());
+  ut_ad(lock_sys->rec_hash.get_n_cells() == lock_sys->prdt_hash.get_n_cells());
+  ut_ad(lock_sys->rec_hash.get_n_cells() ==
+        lock_sys->prdt_page_hash.get_n_cells());
-  return hash_calc_cell_id(lock_rec_hash_value(page_id), lock_sys->rec_hash) %
+  return lock_sys->rec_hash.get_cell_id(lock_rec_hash_value(page_id)) %
+Lock_mutex &Latches::Page_shards::get_mutex(const uint64_t cell_id) {
+  return mutexes[cell_id % SHARDS_COUNT];
+}
+
```

### File: `storage/innobase/lock/lock0lock.cc`

**Changed lines:**
```diff
-#include <unordered_set>
+#include "ut0bitset.h"
-Protected by exclusive global lock_sys latch.
+Protected by exclusive global lock_cached_lock_mode_names_mutex.
+/**  Mutex protecting access to lock_cached_lock_mode_names */
+static std::mutex lock_cached_lock_mode_names_mutex;
+
- @return true if ok */
-[[nodiscard]] static bool lock_rec_validate_page(
-    const buf_block_t *block); /*!< in: buffer block */
-#endif                         /* UNIV_DEBUG */
+@param[in]  block  A (possibly freed) block for which we want to validate all
+                   lock queues. If any of the queues is non-empty we
+                   additionally assert that the block was not freed.
+*/
+static void lock_rec_validate_page(const buf_block_t *block);
+#endif /* UNIV_DEBUG */
-  new (lock_sys) lock_sys_t{};
+  new (lock_sys) lock_sys_t{n_cells};
-  lock_sys->rec_hash = ut::new_<hash_table_t>(n_cells);
-  lock_sys->prdt_hash = ut::new_<hash_table_t>(n_cells);
-  lock_sys->prdt_page_hash = ut::new_<hash_table_t>(n_cells);
-
-  hash_table_t *old_hash;
-
-  old_hash = lock_sys->rec_hash;
-  lock_sys->rec_hash = ut::new_<hash_table_t>(n_cells);
-  HASH_MIGRATE(old_hash, lock_sys->rec_hash, lock_t, hash,
-               lock_rec_lock_hash_value);
-  ut::delete_(old_hash);
+  /* This invalidates All_lock_iterators */
+  lock_sys->n_resizes++;
+
+  lock_sys->rec_hash.resize(n_cells);
-  old_hash = lock_sys->prdt_hash;
-  lock_sys->prdt_hash = ut::new_<hash_table_t>(n_cells);
-  HASH_MIGRATE(old_hash, lock_sys->prdt_hash, lock_t, hash,
-               lock_rec_lock_hash_value);
-  ut::delete_(old_hash);
+  lock_sys->prdt_hash.resize(n_cells);
-  old_hash = lock_sys->prdt_page_hash;
-  lock_sys->prdt_page_hash = ut::new_<hash_table_t>(n_cells);
-  HASH_MIGRATE(old_hash, lock_sys->prdt_page_hash, lock_t, hash,
-               lock_rec_lock_hash_value);
-  ut::delete_(old_hash);
+  lock_sys->prdt_page_hash.resize(n_cells);
+}
+void Locks_hashtable::resize(size_t n_cells) {
+  auto new_ht = ut::new_<hash_table_t>(n_cells);
+  HASH_MIGRATE(ht.get(), new_ht, lock_t, hash, lock_rec_lock_hash_value);
... (truncated)
```

### File: `storage/innobase/lock/lock0prdt.cc`

**Changed lines:**
```diff
-  lock_prdt_t *cur_prdt = lock_get_prdt_from_lock(lock2);
-
-  const bool is_hp = trx_is_high_priority(trx);
+    const bool is_hp = trx_is_high_priority(trx);
+    lock_prdt_t *cur_prdt = lock_get_prdt_from_lock(lock2);
-  lock_t *lock;
-
-
-  for (lock = lock_rec_get_first(lock_hash_get(type_mode), block, PRDT_HEAPNO);
-       lock != nullptr; lock = lock_rec_get_next(PRDT_HEAPNO, lock)) {
-    ut_ad(lock->type_mode & (LOCK_PREDICATE | LOCK_PRDT_PAGE));
-
-    if (lock->trx == trx && !(lock->type_mode & LOCK_INSERT_INTENTION) &&
-        !lock_get_wait(lock) &&
-        lock_mode_stronger_or_eq(
-            lock_get_mode(lock),
-            static_cast<lock_mode>(precise_mode & LOCK_MODE_MASK))) {
-      if (lock->type_mode & LOCK_PRDT_PAGE) {
-        return (lock);
-      }
-
-      ut_ad(lock->type_mode & LOCK_PREDICATE);
-      lock_prdt_t *cur_prdt = lock_get_prdt_from_lock(lock);
-
-      /* if the lock predicate operator is the same
-      as the one to look, and prdicate test is successful,
-      then we find a lock */
-      if (cur_prdt->op == prdt->op &&
-          lock_prdt_consistent(cur_prdt, prdt, 0, lock->index->rtr_srs.get())) {
-        return (lock);
-      }
-    }
-  }
-
-  return (nullptr);
+  return lock_hash_get(type_mode).find_on_record(
+      RecID{block->get_page_id(), PRDT_HEAPNO}, [&](lock_t *lock) {
+        ut_ad(lock->type_mode & (LOCK_PREDICATE | LOCK_PRDT_PAGE));
+
+        if (lock->trx == trx && !(lock->type_mode & LOCK_INSERT_INTENTION) &&
+            !lock_get_wait(lock) &&
+            lock_mode_stronger_or_eq(
+                lock_get_mode(lock),
+                static_cast<lock_mode>(precise_mode & LOCK_MODE_MASK))) {
+          if (lock->type_mode & LOCK_PRDT_PAGE) {
+            return true;
+          }
+
+          ut_ad(lock->type_mode & LOCK_PREDICATE);
+          lock_prdt_t *cur_prdt = lock_get_prdt_from_lock(lock);
... (truncated)
```

### File: `storage/innobase/row/row0purge.cc`

**Changed lines:**
```diff
-          if (!lock_test_prdt_page_lock(trx, page_get_page_id(page)) &&
+          if (lock_other_has_prdt_page_lock(trx, page_get_page_id(page)) &&
```

### File: `storage/innobase/srv/srv0mon.cc`

**Changed lines:**
```diff
-ulint monitor_set_tbl[(NUM_MONITOR + NUM_BITS_ULINT - 1) / NUM_BITS_ULINT];
+std::bitset<NUM_MONITOR> monitor_set_tbl;
```

### File: `storage/innobase/trx/trx0i_s.cc`

**Changed lines:**
```diff
-  ut_ad(row->lock_immutable_id != 0);
-  ut_ad(row->lock_trx_immutable_id != 0);
+  ut_ad(row->lock_guid);
+  ut_ad(row->lock_guid.m_trx_guid);
+  ut_a(rec != nullptr);
-  row->lock_immutable_id = lock_get_immutable_id(lock);
-  row->lock_trx_immutable_id = lock_get_trx_immutable_id(lock);
+  row->lock_guid = lock_guid_t(*lock);
-    const lock_t *curr_lock;
-    lock_queue_iterator_t iter;
-
+    bool out_of_memory = false;
+    locksys::find_blockers(*wait_lock, [&](const lock_t &curr_lock) {
+      blocking_lock_row = add_lock_to_cache(cache, &curr_lock,
+                                            /* heap_no is the same
+                                            for the wait and waited
+                                            locks */
+                                            wait_lock_heap_no);
-    lock_queue_iterator_reset(&iter, wait_lock, ULINT_UNDEFINED);
-    locksys::Trx_locks_cache wait_lock_cache{};
-    for (curr_lock = lock_queue_iterator_get_prev(&iter); curr_lock != nullptr;
-         curr_lock = lock_queue_iterator_get_prev(&iter)) {
-      if (locksys::has_to_wait(wait_lock, curr_lock, wait_lock_cache)) {
-        /* add the lock that is
-        blocking trx->lock.wait_lock */
-        blocking_lock_row = add_lock_to_cache(cache, curr_lock,
-                                              /* heap_no is the same
-                                              for the wait and waited
-                                              locks */
-                                              wait_lock_heap_no);
-
-        /* memory could not be allocated */
-        if (blocking_lock_row == nullptr) {
-          return false;
-        }
+      /* memory could not be allocated */
+      if (blocking_lock_row == nullptr) {
+        out_of_memory = true;
+        return true;  // stop iterating
-    }
+      return false;
+    });
+    return !out_of_memory;
-constexpr const char *LOCK_RECORD_ID_FORMAT =
-    UINT64PF ":" SPACE_ID_PF ":" PAGE_NO_PF ":" ULINTPF ":" UINT64PF;
-constexpr const char *LOCK_TABLE_ID_FORMAT = UINT64PF ":" UINT64PF ":" UINT64PF;
-/** Crafts a lock id string from a i_s_locks_row_t object. Returns its
- second argument. This function aborts if there is not enough space in
- lock_id. Be sure to provide at least TRX_I_S_LOCK_ID_MAX_LEN + 1 if you
- want to be 100% sure that it will not abort.
... (truncated)
```

### File: `storage/innobase/trx/trx0purge.cc`

**Changed lines:**
```diff
+#include "ut0math.h"
-  const std::size_t max_n =
-      (m_total_rec + n_purge_threads - 1) / n_purge_threads;
+  const std::size_t max_n = ut::div_ceil(m_total_rec, n_purge_threads);
-  const std::size_t max_n =
-      (m_total_rec + n_purge_threads - 1) / n_purge_threads;
+  const std::size_t max_n = ut::div_ceil(m_total_rec, n_purge_threads);
-  const std::size_t max_n =
-      (m_total_rec + n_purge_threads - 1) / n_purge_threads;
+  const std::size_t max_n = ut::div_ceil(m_total_rec, n_purge_threads);
```

### File: `storage/innobase/trx/trx0trx.cc`

**Changed lines:**
```diff
+trx_guid_t::trx_guid_t(const trx_t &trx)
+    : m_immutable_id(reinterpret_cast<uint64_t>(&trx)),
+      m_version(trx.version) {}
+
```

### File: `storage/innobase/ut/ut0new.cc`

**Changed lines:**
```diff
+PSI_memory_key mem_key_lock_sys;
+    {&mem_key_lock_sys, "lock_sys", 0, 0, PSI_DOCUMENT_ME},
```

### File: `unittest/gunit/innodb/CMakeLists.txt`

**Changed lines:**
```diff
+  ut0bitset
-  ut0rnd
+  ut0rnd
```

### File: `unittest/gunit/innodb/ut0bitset-t.cc`

**Changed lines:**
```diff
+/* Copyright (c) 2021, 2024, Oracle and/or its affiliates.
+
+   This program is free software; you can redistribute it and/or modify
+   it under the terms of the GNU General Public License, version 2.0,
+   as published by the Free Software Foundation.
+
+   This program is designed to work with certain software (including
+   but not limited to OpenSSL) that is licensed under separate terms,
+   as designated in a particular file or component or in included license
+   documentation.  The authors of MySQL hereby grant you an additional
+   permission to link the program and your derivative works with the
+   separately licensed software that they have either included with
+   the program or referenced in the documentation.
+
+   This program is distributed in the hope that it will be useful,
+   but WITHOUT ANY WARRANTY; without even the implied warranty of
+   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
+   GNU General Public License, version 2.0, for more details.
+
+   You should have received a copy of the GNU General Public License
+   along with this program; if not, write to the Free Software
+   Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA */
+
+/* See http://code.google.com/p/googletest/wiki/Primer */
+
+#include <gtest/gtest.h>
+
+#include "storage/innobase/include/ut0bitset.h"
+
+namespace innodb_ut0bitset_unittest {
+
+TEST(ut0bitset, find_set_handles_misaligned_ranges) {
+  alignas(64) byte base_data[1000] = {};
+  for (int a = 0; a < 8; ++a) {
+    for (int len = 0; len < 10; ++len) {
+      Bitset bs(base_data + a, len);
+      for (int b = 0; b < len * 8; ++b) {
+        assert(!bs.test(b));
+        base_data[a + b / 8] ^= 1U << b % 8;
+        assert(bs.test(b));
+        for (int q = 0; q < len * 8; ++q) {
+          auto found = bs.find_set(q);
+          if (q <= b) {
+            ASSERT_EQ(found, b);
+          } else {
+            ASSERT_EQ(found, bs.NOT_FOUND);
+          }
+        }
+        base_data[a + b / 8] ^= 1U << b % 8;
+      }
... (truncated)
```

### File: `unittest/gunit/innodb/ut0math-t.cc`

**Changed lines:**
```diff
+#include <cstdint>
+TEST(ut0math, countr_zero) {
+  ASSERT_EQ(ut::countr_zero(0), 64);
+  ASSERT_EQ(ut::countr_zero(~uint64_t{0}), 0);
+  for (int p = 0; p < 64; ++p) {
+    ASSERT_EQ(ut::countr_zero(uint64_t{1} << p), p);
+    ASSERT_EQ(ut::countr_zero(~uint64_t{0} << p), p);
+    for (int t = 0; t < 100; ++t) {
+      const auto r = (uint64_t)(rand() | 1) << p;
+      ASSERT_EQ(ut::countr_zero(r), p);
+    }
+  }
+}
+TEST(ut0math, div_ceil) {
+  ASSERT_EQ(ut::div_ceil(7, 3), 3);
+  ASSERT_EQ(ut::div_ceil(7, -3), -2);
+  ASSERT_EQ(ut::div_ceil(-7, 3), -2);
+  ASSERT_EQ(ut::div_ceil(-7, -3), 3);
+  ASSERT_EQ(ut::div_ceil(uint8_t{247}, uint8_t{10}), uint8_t{25});
+  ASSERT_EQ(ut::div_ceil(uint8_t{255}, uint8_t{1}), uint8_t{255});
+  ASSERT_EQ(ut::div_ceil(int8_t{-128}, int8_t{1}), int8_t{-128});
+}
```
