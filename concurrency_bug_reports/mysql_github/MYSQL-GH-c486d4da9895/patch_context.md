# Patch Context: MYSQL-GH-c486d4da9895

## Section 1
- **Source**: https://github.com/mysql/mysql-server/commit/c486d4da989502377996027b61330c4314fcfdf7

### Commit Message
```
[PATCH] Fix bit-rot left by the multiple buffer pools patch.

Rename buf_pool_watch, buf_pool_mutex, buf_pool_zip_mutex
to buf_pool->watch, buf_pool->mutex, buf_pool->zip_mutex
in comments. Refer to buf_pool->flush_list_mutex instead of
flush_list_mutex.

Remove obsolete declarations of buf_pool_mutex and buf_pool_zip_mutex.
---
 storage/innobase/buf/buf0buddy.c      |  2 +-
 storage/innobase/buf/buf0buf.c        |  6 ++--
 storage/innobase/buf/buf0flu.c        | 18 +++++------
 storage/innobase/buf/buf0lru.c        | 10 +++---
 storage/innobase/include/buf0buddy.h  |  2 +-
 storage/innobase/include/buf0buddy.ic |  4 +--
 storage/innobase/include/buf0buf.h    | 45 ++++++++++++---------------
 storage/innobase/include/buf0flu.h    |  2 +-
 storage/innobase/sync/sync0sync.c     |  4 +--
 9 files changed, 44 insertions(+), 49 deletions(-)
```

### File: `storage/innobase/buf/buf0buddy.c`

**Changed lines:**
```diff
-buf_pool->mutex and must not hold buf_pool_zip_mutex or any block->mutex.
+buf_pool->mutex and must not hold buf_pool->zip_mutex or any block->mutex.
```

### File: `storage/innobase/buf/buf0buf.c`

**Changed lines:**
```diff
-The access to this list is protected by flush_list_mutex.
+The access to this list is protected by buf_pool->flush_list_mutex.
-			/* bpage is pointing to buf_pool_watch[],
-			which is protected by buf_pool_mutex.
+			/* bpage is pointing to buf_pool->watch[],
+			which is protected by buf_pool->mutex.
```

### File: `storage/innobase/buf/buf0flu.c`

**Changed lines:**
```diff
-	/* The field in_LRU_list is protected by buf_pool_mutex, which
+	/* The field in_LRU_list is protected by buf_pool->mutex, which
-	/* We are not holding buf_pool_mutex or block_mutex here.
+	/* We are not holding buf_pool->mutex or block_mutex here.
-NOTE: buf_pool_mutex and block->mutex must be held upon entering this
+NOTE: buf_pool->mutex and block->mutex must be held upon entering this
-		/* A page in flush_list can be in BUF_BLOCK_REMOVE_HASH
-		state. This happens when a page is in the middle of
-		being relocated. In that case the original descriptor
-		can have this state and still be in the flush list
-		waiting to acquire the flush_list_mutex to complete
-		the relocation. */
+		/* A page in buf_pool->flush_list can be in
+		BUF_BLOCK_REMOVE_HASH state. This happens when a page
+		is in the middle of being relocated. In that case the
+		original descriptor can have this state and still be
+		in the flush list waiting to acquire the
+		buf_pool->flush_list_mutex to complete the relocation. */
```

### File: `storage/innobase/buf/buf0lru.c`

**Changed lines:**
```diff
-		buf_pool_mutex and block_mutex.  It is safe to check
-		them while holding buf_pool_mutex only. */
+		buf_pool->mutex and block_mutex.  It is safe to check
+		them while holding buf_pool->mutex only. */
-						buf_pool_mutex. */
+						buf_pool->mutex. */
-release buf_pool_mutex.  Furthermore, the page frame will no longer be
+release buf_pool->mutex.  Furthermore, the page frame will no longer be
-The caller must hold buf_pool_mutex and buf_page_get_mutex(bpage) and
+The caller must hold buf_pool->mutex and buf_page_get_mutex(bpage) and
```

### File: `storage/innobase/include/buf0buddy.h`

**Changed lines:**
```diff
-buf_pool->mutex and must not hold buf_pool_zip_mutex or any
+buf_pool->mutex and must not hold buf_pool->zip_mutex or any
```

### File: `storage/innobase/include/buf0buddy.ic`

**Changed lines:**
```diff
-buf_pool->mutex and must not hold buf_pool_zip_mutex or any block->mutex.
+buf_pool->mutex and must not hold buf_pool->zip_mutex or any block->mutex.
-buf_pool->mutex and must not hold buf_pool_zip_mutex or any
+buf_pool->mutex and must not hold buf_pool->zip_mutex or any
```

### File: `storage/innobase/include/buf0buf.h`

**Changed lines:**
```diff
-					watch, element of buf_pool_watch[] */
+					watch, element of buf_pool->watch[] */
-					also protected by buf_pool_mutex;
+					also protected by buf_pool->mutex;
-					buf_pool_watch */
+					buf_pool->watch */
-	All these are protected by buf_pool_mutex. */
+	All these are protected by buf_pool->mutex. */
-					buf_pool_mutex or by
-					flush_list_mutex, in one of the
-					following lists in buf_pool:
+					buf_pool->mutex or by
+					buf_pool->flush_list_mutex,
+					in one of the following lists in
+					buf_pool:
-					covered by flush_list_mutex.
+					covered by buf_pool->flush_list_mutex.
-					protected by buf_pool_mutex.
+					protected by buf_pool->mutex.
-					when flush_list_mutex is free, the
-					following should hold: in_flush_list
+					when buf_pool->flush_list_mutex is
+					free, the following should hold:
+					in_flush_list
-					and flush_list_mutex. Hence
+					and buf_pool->flush_list_mutex. Hence
-					buf_pool_mutex is free, the following
+					buf_pool->mutex is free, the following
-					and flush_list_mutex. Hence
+					and buf_pool->flush_list_mutex. Hence
-/** mutex protecting the buffer pool struct and control blocks, except the
-read-write lock in them */
-extern mutex_t	buf_pool_mutex;
-/** mutex protecting the control blocks of compressed-only pages
-(of type buf_page_t, not buf_block_t) */
-extern mutex_t	buf_pool_zip_mutex;
-
-/** @name Accessors for buf_pool_mutex.
-Use these instead of accessing buf_pool_mutex directly. */
+/** @name Accessors for buf_pool->mutex.
+Use these instead of accessing buf_pool->mutex directly. */
-/** Test if buf_pool_mutex is owned. */
+/** Test if a buffer pool mutex is owned. */
-/** Acquire the buffer pool mutex. */
+/** Acquire a buffer pool mutex. */
```

### File: `storage/innobase/include/buf0flu.h`

**Changed lines:**
```diff
-NOTE: buf_pool_mutex and block->mutex must be held upon entering this
+NOTE: buf_pool->mutex and block->mutex must be held upon entering this
```

### File: `storage/innobase/sync/sync0sync.c`

**Changed lines:**
```diff
-		(buf_pool_mutex), or it is allowed to latch only ONE
-		buffer block (block->mutex or buf_pool_zip_mutex). */
+		(buf_pool->mutex), or it is allowed to latch only ONE
+		buffer block (block->mutex or buf_pool->zip_mutex). */
```
