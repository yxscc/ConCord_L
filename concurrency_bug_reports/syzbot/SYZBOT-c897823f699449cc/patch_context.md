# Patch Context: SYZBOT-c897823f699449cc

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d358e5254674b70f34c847715ca509e46eb81e6f

### Commit Message
```
[PATCH 01/29] dm-crypt: Use MD5 library instead of crypto_shash

The lmk IV mode, which dm-crypt supports for Loop-AES compatibility,
involves an MD5 computation.  Update its implementation to use the MD5
library API instead of crypto_shash.  This has many benefits, such as:

- Simpler code.  Notably, much of the error-handling code is no longer
  needed, since the library functions can't fail.

- Reduced stack usage.  crypt_iv_lmk_one() now allocates only 112 bytes
  on the stack instead of 520 bytes.

- The library functions are strongly typed, preventing bugs like
  https://lore.kernel.org/r/f1625ddc-e82e-4b77-80c2-dc8e45b54848@gmail.com

- Slightly improved performance, as the library provides direct access
  to the MD5 code without unnecessary overhead such as indirect calls.

To preserve the existing behavior of lmk support being disabled when the
kernel is booted with "fips=1", make crypt_iv_lmk_ctr() check
fips_enabled itself.  Previously it relied on crypto_alloc_shash("md5")
failing.  (I don't know for sure that lmk *actually* needs to be
disallowed in FIPS mode; this just preserves the existing behavior.)

Signed-off-by: Eric Biggers <ebiggers@kernel.org>
Signed-off-by: Mikulas Patocka <mpatocka@redhat.com>
Acked-by: Ard Biesheuvel <ardb@kernel.org>
---
 drivers/md/Kconfig    |  1 +
 drivers/md/dm-crypt.c | 76 ++++++++++++-------------------------------
 2 files changed, 22 insertions(+), 55 deletions(-)
```

### File: `drivers/md/Kconfig`

**Changed lines:**
```diff
+	select CRYPTO_LIB_MD5 # needed by lmk IV mode
```

### File: `drivers/md/dm-crypt.c`

**Changed lines:**
```diff
+#include <linux/fips.h>
-	struct crypto_shash *hash_tfm;
-	if (lmk->hash_tfm && !IS_ERR(lmk->hash_tfm))
-		crypto_free_shash(lmk->hash_tfm);
-	lmk->hash_tfm = NULL;
-
-	lmk->hash_tfm = crypto_alloc_shash("md5", 0,
-					   CRYPTO_ALG_ALLOCATES_MEMORY);
-	if (IS_ERR(lmk->hash_tfm)) {
-		ti->error = "Error initializing LMK hash";
-		return PTR_ERR(lmk->hash_tfm);
+	if (fips_enabled) {
+		ti->error = "LMK support is disabled due to FIPS";
+		/* ... because it uses MD5. */
+		return -EINVAL;
-		crypt_iv_lmk_dtr(cc);
-		       crypto_shash_digestsize(lmk->hash_tfm));
+		       MD5_DIGEST_SIZE);
-static int crypt_iv_lmk_one(struct crypt_config *cc, u8 *iv,
-			    struct dm_crypt_request *dmreq,
-			    u8 *data)
+static void crypt_iv_lmk_one(struct crypt_config *cc, u8 *iv,
+			     struct dm_crypt_request *dmreq, u8 *data)
-	SHASH_DESC_ON_STACK(desc, lmk->hash_tfm);
-	union {
-		struct md5_state md5state;
-		u8 state[CRYPTO_MD5_STATESIZE];
-	} u;
+	struct md5_ctx ctx;
-	int i, r;
-	desc->tfm = lmk->hash_tfm;
-
-	r = crypto_shash_init(desc);
-	if (r)
-		return r;
+	md5_init(&ctx);
-	if (lmk->seed) {
-		r = crypto_shash_update(desc, lmk->seed, LMK_SEED_SIZE);
-		if (r)
-			return r;
-	}
+	if (lmk->seed)
+		md5_update(&ctx, lmk->seed, LMK_SEED_SIZE);
-	r = crypto_shash_update(desc, data + 16, 16 * 31);
-	if (r)
-		return r;
+	md5_update(&ctx, data + 16, 16 * 31);
-	r = crypto_shash_update(desc, (u8 *)buf, sizeof(buf));
-	if (r)
-		return r;
... (truncated)
```

### File: `drivers/md/dm-crypt.c`

**Changed lines:**
```diff
-						1 << folio_order(fi.folio));
+						folio_nr_pages(fi.folio));
```

### File: `drivers/md/dm-core.h`

**Changed lines:**
```diff
-	unsigned int nr_zones;
```

### File: `drivers/md/dm-zone.c`

**Changed lines:**
```diff
-	md->nr_zones = disk->nr_zones;
-
-		md->nr_zones = 0;
```

### File: `drivers/md/dm-sysfs.c`

**Changed lines:**
```diff
-	sprintf(buf, "%d\n", dm_suspended_md(md));
-
-	return strlen(buf);
+	return sysfs_emit(buf, "%d\n", dm_suspended_md(md));
-	sprintf(buf, "%d\n", true);
-
-	return strlen(buf);
+	return sysfs_emit(buf, "%d\n", true);
```

### File: `drivers/md/dm-table.c`

**Changed lines:**
```diff
+/*
+ * This function will be skipped by noflush reloads of immutable request
+ * based devices (dm-mpath).
+ */
```

### File: `drivers/md/dm-thin.c`

**Changed lines:**
```diff
-	/*
-	 * The dm_noflush_suspending flag has been cleared by now, so
-	 * unfortunately we must always run this.
-	 */
-	noflush_work(tc, do_noflush_stop);
+	if (dm_noflush_suspending(ti))
+		noflush_work(tc, do_noflush_stop);
```

### File: `drivers/md/dm.c`

**Changed lines:**
```diff
-	int ret;
-	ret = dm_table_set_restrictions(t, md->queue, limits);
-	if (ret) {
-		set_capacity(md->disk, old_size);
-		old_map = ERR_PTR(ret);
-		goto out;
+	if (limits) {
+		int ret = dm_table_set_restrictions(t, md->queue, limits);
+		if (ret) {
+			set_capacity(md->disk, old_size);
+			old_map = ERR_PTR(ret);
+			goto out;
+		}
+	clear_bit(DMF_NOFLUSH_SUSPENDING, &md->flags);
+	bool update_limits = true;
+	/*
+	 * To avoid a potential deadlock locking the queue limits, disallow
+	 * updating the queue limits during a table swap, when updating an
+	 * immutable request-based dm device (dm-multipath) during a noflush
+	 * suspend. It is userspace's responsibility to make sure that the new
+	 * table uses the same limits as the existing table, if it asks for a
+	 * noflush suspend.
+	 */
+	if (dm_request_based(md) && md->immutable_target &&
+	    __noflush_suspending(md))
+		update_limits = false;
-	if (dm_table_has_no_data_devices(table)) {
+	else if (dm_table_has_no_data_devices(table)) {
-	if (!live_map) {
+	if (update_limits && !live_map) {
-	map = __bind(md, table, &limits);
+	map = __bind(md, table, update_limits ? &limits : NULL);
-	 * This flag is cleared before dm_suspend returns.
-	if (noflush)
-		clear_bit(DMF_NOFLUSH_SUSPENDING, &md->flags);
- The crypto layer now always enables the architecture-optimized SHA-1,
- dm-verity now uses crypto_shash instead of crypto_ahash, preventing
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
-	DMINFO("%s using \"%s\"", alg_name, crypto_shash_driver_name(shash));
```

### File: `drivers/md/Kconfig`

**Changed lines:**
```diff
+	select CRYPTO_LIB_SHA256
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
-	struct shash_desc *desc = &io->hash_desc;
+	struct shash_desc *desc;
+	if (likely(v->use_sha256_lib)) {
+		struct sha256_ctx *ctx = &io->hash_ctx.sha256;
+
+		/*
+		 * Fast path using SHA-256 library.  This is enabled only for
+		 * verity version 1, where the salt is at the beginning.
+		 */
+		*ctx = *v->initial_hashstate.sha256;
+		sha256_update(ctx, data, len);
+		sha256_final(ctx, digest);
+		return 0;
+	}
+
+	desc = &io->hash_ctx.shash;
-	if (unlikely(v->initial_hashstate == NULL)) {
+	if (unlikely(v->initial_hashstate.shash == NULL)) {
-		r = crypto_shash_import(desc, v->initial_hashstate) ?:
+		r = crypto_shash_import(desc, v->initial_hashstate.shash) ?:
-	kfree(v->initial_hashstate);
+	kfree(v->initial_hashstate.shash);
-	io = kmalloc(sizeof(*io) + crypto_shash_descsize(v->shash_tfm),
-		     GFP_KERNEL);
+	io = kmalloc(v->ti->per_io_data_size, GFP_KERNEL);
+	if (likely(v->version && strcmp(alg_name, "sha256") == 0)) {
+		/*
+		 * Fast path: use the library API for reduced overhead and
+		 * interleaved hashing support.
+		 */
+		v->use_sha256_lib = true;
+		ti->per_io_data_size =
+			offsetofend(struct dm_verity_io, hash_ctx.sha256);
+	} else {
+		/* Fallback case: use the generic crypto API. */
+		ti->per_io_data_size =
+			offsetofend(struct dm_verity_io, hash_ctx.shash) +
+			crypto_shash_descsize(shash);
+	}
-	if (v->version) { /* Version 1: salt at beginning */
+	if (likely(v->use_sha256_lib)) {
+		/* Implies version 1: salt at beginning */
+		v->initial_hashstate.sha256 =
+			kmalloc(sizeof(struct sha256_ctx), GFP_KERNEL);
+		if (!v->initial_hashstate.sha256) {
+			ti->error = "Cannot allocate initial hash state";
+			return -ENOMEM;
+		}
+		sha256_init(v->initial_hashstate.sha256);
+		sha256_update(v->initial_hashstate.sha256,
... (truncated)
```

### File: `drivers/md/dm-verity.h`

**Changed lines:**
```diff
+#include <crypto/sha2.h>
-	u8 *initial_hashstate;	/* salted initial state, if version >= 1 */
+	union {
+		struct sha256_ctx *sha256;	/* for use_sha256_lib=1 */
+		u8 *shash;			/* for use_sha256_lib=0 */
+	} initial_hashstate; /* salted initial state, if version >= 1 */
+	bool use_sha256_lib:1;	/* use SHA-256 library instead of generic crypto API */
-	 * Temporary space for hashing.  This is variable-length and must be at
-	 * the end of the struct.  struct shash_desc is just the fixed part;
-	 * it's followed by a context of size crypto_shash_descsize(shash_tfm).
+	 * Temporary space for hashing.  Either sha256 or shash is used,
+	 * depending on the value of use_sha256_lib.  If shash is used,
+	 * then this field is variable-length, with total size
+	 * sizeof(struct shash_desc) + crypto_shash_descsize(shash_tfm).
+	 * For this reason, this field must be the end of the struct.
-	struct shash_desc hash_desc;
+	union {
+		struct sha256_ctx sha256;
+		struct shash_desc shash;
+	} hash_ctx;
- Make various functions take want_digest as a parameter rather than
- Add a new tmp_digest field, and use this instead of real_digest when
```

### File: `drivers/md/dm-verity-fec.c`

**Changed lines:**
```diff
-			  u8 *want_digest, u8 *data)
+			  const u8 *want_digest, const u8 *data)
-				 verity_io_real_digest(v, io))))
+				 io->tmp_digest)))
-	return memcmp(verity_io_real_digest(v, io), want_digest,
-		      v->digest_size) != 0;
+	return memcmp(io->tmp_digest, want_digest, v->digest_size) != 0;
-			  bool use_erasures)
+			  const u8 *want_digest, bool use_erasures)
-			verity_io_real_digest(v, io));
+			io->tmp_digest);
-	if (memcmp(verity_io_real_digest(v, io), verity_io_want_digest(v, io),
-		   v->digest_size)) {
+	if (memcmp(io->tmp_digest, want_digest, v->digest_size)) {
-		      enum verity_block_type type, sector_t block, u8 *dest)
+		      enum verity_block_type type, const u8 *want_digest,
+		      sector_t block, u8 *dest)
-	r = fec_decode_rsb(v, io, fio, rsb, offset, false);
+	r = fec_decode_rsb(v, io, fio, rsb, offset, want_digest, false);
-		r = fec_decode_rsb(v, io, fio, rsb, offset, true);
+		r = fec_decode_rsb(v, io, fio, rsb, offset, want_digest, true);
```

### File: `drivers/md/dm-verity-fec.h`

**Changed lines:**
```diff
-			     enum verity_block_type type, sector_t block,
-			     u8 *dest);
+			     enum verity_block_type type, const u8 *want_digest,
+			     sector_t block, u8 *dest);
+				    const u8 *want_digest,
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
- * On successful return, verity_io_want_digest(v, io) contains the hash value
- * for a lower tree level or for the data block (if we're at the lowest level).
+ * On successful return, want_digest contains the hash value for a lower tree
+ * level or for the data block (if we're at the lowest level).
- * against current value of verity_io_want_digest(v, io).
+ * against current value of want_digest.
-				      hash_block, data) == 0) {
+				      want_digest, hash_block, data) == 0) {
-				verity_io_real_digest(v, io));
+				io->tmp_digest);
-		if (likely(memcmp(verity_io_real_digest(v, io), want_digest,
+		if (likely(memcmp(io->tmp_digest, want_digest,
-					     hash_block, data) == 0)
+					     want_digest, hash_block, data) == 0)
-				   sector_t cur_block, u8 *dest)
+				   const u8 *want_digest, sector_t cur_block,
+				   u8 *dest)
-			verity_io_real_digest(v, io));
+			io->tmp_digest);
-	if (memcmp(verity_io_real_digest(v, io),
-		   verity_io_want_digest(v, io), v->digest_size)) {
+	if (memcmp(io->tmp_digest, want_digest, v->digest_size)) {
-					    struct bio *bio, sector_t blkno,
-					    u8 *data)
+					    struct bio *bio,
+					    const u8 *want_digest,
+					    sector_t blkno, u8 *data)
-	if (verity_recheck(v, io, blkno, data) == 0) {
+	if (verity_recheck(v, io, want_digest, blkno, data) == 0) {
-	if (verity_fec_decode(v, io, DM_VERITY_BLOCK_TYPE_DATA, blkno,
-			      data) == 0)
+	if (verity_fec_decode(v, io, DM_VERITY_BLOCK_TYPE_DATA, want_digest,
+			      blkno, data) == 0)
-		r = verity_handle_data_hash_mismatch(v, io, bio, cur_block,
-						     data);
+		r = verity_handle_data_hash_mismatch(v, io, bio,
+						     verity_io_want_digest(v, io),
+						     cur_block, data);
```

### File: `drivers/md/dm-verity.h`

**Changed lines:**
```diff
+	u8 tmp_digest[HASH_MAX_DIGESTSIZE];
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
-					    const u8 *want_digest,
-					    sector_t blkno, u8 *data)
+					    struct pending_block *block)
+	const u8 *want_digest = block->want_digest;
+	sector_t blkno = block->blkno;
+	u8 *data = block->data;
+
+static void verity_clear_pending_blocks(struct dm_verity_io *io)
+{
+	int i;
+
+	for (i = io->num_pending - 1; i >= 0; i--) {
+		kunmap_local(io->pending_blocks[i].data);
+		io->pending_blocks[i].data = NULL;
+	}
+	io->num_pending = 0;
+}
+
+static int verity_verify_pending_blocks(struct dm_verity *v,
+					struct dm_verity_io *io,
+					struct bio *bio)
+{
+	const unsigned int block_size = 1 << v->data_dev_block_bits;
+	int i, r;
+
+	if (io->num_pending == 2) {
+		/* num_pending == 2 implies that the algorithm is SHA-256 */
+		sha256_finup_2x(v->initial_hashstate.sha256,
+				io->pending_blocks[0].data,
+				io->pending_blocks[1].data, block_size,
+				io->pending_blocks[0].real_digest,
+				io->pending_blocks[1].real_digest);
+	} else {
+		for (i = 0; i < io->num_pending; i++) {
+			r = verity_hash(v, io, io->pending_blocks[i].data,
+					block_size,
+					io->pending_blocks[i].real_digest);
+			if (unlikely(r))
+				return r;
+		}
+	}
+
+	for (i = 0; i < io->num_pending; i++) {
+		struct pending_block *block = &io->pending_blocks[i];
+
+		if (likely(memcmp(block->real_digest, block->want_digest,
+				  v->digest_size) == 0)) {
+			if (v->validated_blocks)
+				set_bit(block->blkno, v->validated_blocks);
+		} else {
... (truncated)
```

### File: `drivers/md/dm-verity.h`

**Changed lines:**
```diff
+	bool use_sha256_finup_2x:1; /* use interleaved hashing optimization */
+struct pending_block {
+	void *data;
+	sector_t blkno;
+	u8 want_digest[HASH_MAX_DIGESTSIZE];
+	u8 real_digest[HASH_MAX_DIGESTSIZE];
+};
+
-	u8 real_digest[HASH_MAX_DIGESTSIZE];
-	u8 want_digest[HASH_MAX_DIGESTSIZE];
+
+	/*
+	 * This is the queue of data blocks that are pending verification.  When
+	 * the crypto layer supports interleaved hashing, we allow multiple
+	 * blocks to be queued up in order to utilize it.  This can improve
+	 * performance significantly vs. sequential hashing of each block.
+	 */
+	int num_pending;
+	struct pending_block pending_blocks[2];
-static inline u8 *verity_io_real_digest(struct dm_verity *v,
-					struct dm_verity_io *io)
-{
-	return io->real_digest;
-}
-
-static inline u8 *verity_io_want_digest(struct dm_verity *v,
-					struct dm_verity_io *io)
-{
-	return io->want_digest;
-}
-
```

### File: `drivers/md/dm.c`

**Changed lines:**
```diff
-	DMWARN("CONFIG_IMA_DISABLE_HTABLE is disabled."
+	DMINFO("CONFIG_IMA_DISABLE_HTABLE is disabled."
```

### File: `Documentation/admin-guide/device-mapper/verity.rst`

**Changed lines:**
```diff
-V (for Valid) is returned if every check performed so far was valid.
-If any check failed, C (for Corruption) is returned.
+1. V (for Valid) is returned if every check performed so far was valid.
+   If any check failed, C (for Corruption) is returned.
+2. Number of corrected blocks by Forward Error Correction.
+   '-' if Forward Error Correction is not enabled.
```

### File: `drivers/md/dm-verity-fec.c`

**Changed lines:**
```diff
-	else if (r > 0)
+	else if (r > 0) {
+		atomic64_inc(&v->fec->corrected);
+	}
```

### File: `drivers/md/dm-verity-fec.h`

**Changed lines:**
```diff
+	atomic64_t corrected; /* corrected errors */
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
+		if (verity_fec_is_enabled(v))
+			DMEMIT(" %lld", atomic64_read(&v->fec->corrected));
+		else
+			DMEMIT(" -");
```

### File: `drivers/md/dm-mpath.c`

**Changed lines:**
```diff
-		    DM_TARGET_PASSES_INTEGRITY,
+		    DM_TARGET_PASSES_INTEGRITY | DM_TARGET_ATOMIC_WRITES,
-device nvme,drive=drv0,serial=foo,logical_block_size=8192,physical_block_size=8192
```

### File: `drivers/md/dm-ebs-target.c`

**Changed lines:**
```diff
-				dm_bufio_mark_partial_buffer_dirty(b, buf_off, buf_off + cur_len);
+				dm_bufio_mark_buffer_dirty(b);
```

### File: `drivers/md/dm-verity-fec.c`

**Changed lines:**
```diff
-	if (fio->level >= DM_VERITY_FEC_MAX_RECURSION) {
-		DMWARN_LIMIT("%s: FEC: recursion too deep", v->data_dev->name);
+	if (fio->level)
-	}
```

### File: `drivers/md/dm-verity-fec.h`

**Changed lines:**
```diff
-/* maximum recursion level for verity_fec_decode */
-#define DM_VERITY_FEC_MAX_RECURSION	4
-
```

### File: `drivers/md/dm-verity-target.c`

**Changed lines:**
```diff
-	.version	= {1, 12, 0},
+	.version	= {1, 13, 0},
```

### File: `drivers/md/dm-verity-fec.c`

**Changed lines:**
```diff
-		fio->bufs[n] = mempool_alloc(&v->fec->extra_pool, GFP_NOWAIT);
+		fio->bufs[n] = kmem_cache_alloc(v->fec->cache, GFP_NOWAIT);
-		mempool_free(fio->bufs[n], &f->extra_pool);
+		if (fio->bufs[n])
+			kmem_cache_free(f->cache, fio->bufs[n]);
-	mempool_exit(&f->extra_pool);
-	ret = mempool_init_slab_pool(&f->extra_pool, 0, f->cache);
-	if (ret) {
-		ti->error = "Cannot allocate FEC buffer extra pool";
-		return ret;
-	}
-
```

### File: `drivers/md/dm-verity-fec.h`

**Changed lines:**
```diff
-	mempool_t extra_pool;	/* mempool for extra buffers */
```

### File: `drivers/md/dm.c`

**Changed lines:**
```diff
+	BUG_ON(bio->bi_opf & REQ_ATOMIC);
-	if (ci->bio->bi_opf & REQ_ATOMIC && len != ci->sector_count)
-		return BLK_STS_IOERR;
+	if (ci->bio->bi_opf & REQ_ATOMIC) {
+		if (unlikely(!dm_target_supports_atomic_writes(ti->type)))
+			return BLK_STS_IOERR;
+		if (unlikely(len != ci->sector_count))
+			return BLK_STS_IOERR;
+	}
```

### File: `drivers/md/dm-crypt.c`

**Changed lines:**
```diff
-static unsigned get_max_request_sectors(struct dm_target *ti, struct bio *bio)
+static unsigned get_max_request_sectors(struct dm_target *ti, struct bio *bio, bool no_split)
-	if (wrt) {
-		/*
-		 * For zoned devices, splitting write operations creates the
-		 * risk of deadlocking queue freeze operations with zone write
-		 * plugging BIO work when the reminder of a split BIO is
-		 * issued. So always allow the entire BIO to proceed.
-		 */
-		if (ti->emulate_zone_append)
-			return bio_sectors(bio);
-
+	if (no_split) {
+		val = -1;
+	} else if (wrt) {
+	bool no_split;
+	 *
+	 * For zoned devices, splitting write operations creates the
+	 * risk of deadlocking queue freeze operations with zone write
+	 * plugging BIO work when the reminder of a split BIO is
+	 * issued. So always allow the entire BIO to proceed.
-	max_sectors = get_max_request_sectors(ti, bio);
-	if (unlikely(bio_sectors(bio) > max_sectors))
+	no_split = (ti->emulate_zone_append && op_is_write(bio_op(bio))) ||
+		   (bio->bi_opf & REQ_ATOMIC);
+	max_sectors = get_max_request_sectors(ti, bio, no_split);
+	if (unlikely(bio_sectors(bio) > max_sectors)) {
+		if (unlikely(no_split))
+			return DM_MAPIO_KILL;
+	}
+
+	limits->atomic_write_hw_unit_max = min(limits->atomic_write_hw_unit_max,
+					       BIO_MAX_VECS << PAGE_SHIFT);
+	limits->atomic_write_hw_max = min(limits->atomic_write_hw_max,
+					  BIO_MAX_VECS << PAGE_SHIFT);
-	.version = {1, 28, 0},
+	.version = {1, 29, 0},
-	.features = DM_TARGET_ZONED_HM,
+	.features = DM_TARGET_ZONED_HM | DM_TARGET_ATOMIC_WRITES,
```

### File: `drivers/md/dm-bufio.c`

**Changed lines:**
```diff
-	unsigned int offset, end;
+	unsigned int offset, end, align;
-		offset &= -DM_BUFIO_WRITE_ALIGN;
-		end += DM_BUFIO_WRITE_ALIGN - 1;
-		end &= -DM_BUFIO_WRITE_ALIGN;
+		align = max(DM_BUFIO_WRITE_ALIGN,
+			bdev_physical_block_size(b->c->bdev));
+		offset &= -align;
+		end += align - 1;
+		end &= -align;
```

### File: `drivers/md/dm-vdo/action-manager.c`

**Changed lines:**
```diff
- * @Scheduler: A function to schedule a default next action.
+ * @scheduler: A function to schedule a default next action.
```

### File: `drivers/md/dm-vdo/admin-state.c`

**Changed lines:**
```diff
- * @operation The operation to be started.
+ * @state: The current admin state.
+ * @operation: The operation to be started.
+ * @state: The current admin state.
+ * @result: The result of the operation.
- * @waiter A completion to notify when the operation is complete; may be NULL.
- * @initiator The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
+ * @operation: The operation to be started.
+ * @waiter: A completion to notify when the operation is complete; may be NULL.
+ * @initiator: The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
- * @waiter     A completion to notify when the operation is complete.
- * @initiator The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
+ * @operation: The operation to be started.
+ * @waiter: A completion to notify when the operation is complete; may be NULL.
+ * @initiator: The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
- * @valid true if the code is of an appropriate type.
- * @code The code which failed to be of the correct type.
- * @what What the code failed to be, for logging.
- * @waiter The completion to notify of the error; may be NULL.
+ * @valid: True if the code is of an appropriate type.
+ * @code: The code which failed to be of the correct type.
+ * @what: What the code failed to be, for logging.
+ * @waiter: The completion to notify of the error; may be NULL.
- * @waiter The completion to finish with an error if the operation is not a drain.
+ * @operation: The operation to check.
+ * @waiter: The completion to finish with an error if the operation is not a drain.
- * @operation The type of drain to initiate.
- * @waiter The completion to notify when the drain is complete.
- * @initiator The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
+ * @operation: The type of drain to initiate.
+ * @waiter: The completion to notify when the drain is complete.
+ * @initiator: The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
+ * @state: The current admin state.
+ * @result: The result of the drain operation.
- * @waiter The completion to finish with an error if the operation is not a load.
+ * @operation: The operation to check.
+ * @waiter: The completion to finish with an error if the operation is not a load.
- * @operation The type of load to initiate.
- * @waiter The completion to notify when the load is complete (may be NULL).
- * @initiator The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
+ * @operation: The type of load to initiate.
+ * @waiter: The completion to notify when the load is complete; may be NULL.
+ * @initiator: The vdo_admin_initiator_fn to call if the operation may begin; may be NULL.
+ * @state: The current admin state.
- * @result The result of the load operation.
... (truncated)
```

### File: `drivers/md/dm-vdo/block-map.c`

**Changed lines:**
```diff
+ * @cache: The page cache.
+ * @cache: The page cache.
+ * @cache: The page cache.
+ * @function_name: The funtion name to report if the assertion fails.
+ * @state: The page state to describe.
+ * @info: The page info to update.
+ * @new_state: The new state to set.
+ * @cache: The page cache.
+ * @cache: The page cache.
+ * @cache: The page cache.
+ * @info: The loaded page info.
+ * @waitq: The list of waiting data_vios.
+ * @cache: The page cache.
+ * @result: The error result to set on the cache.
+ * @completion: The page completion to check.
+ * @info: The page info to launch.
+ * @pbn: The absolute physical block number of the page to load.
+ * @info: The page info to save.
+ * @info: The page info to save.
+ * @waiter: The page completion waiter to check.
+ * @info: The page info to allocate a page for.
+ * @cache: The page cache.
-/**
- * discard_page_for_completion() - Helper used to trigger a discard so that the completion can get
- *                                 a different page.
- */
+ * @completion: The page completion to release.
-/**
- * load_page_for_completion() - Helper function to load a page as described by a VDO Page
- *                              Completion.
- */
+ * @cache: The page cache.
+ * @forest: The block map forest.
+ * @root_index: The root index of the tree to search.
+ * @height: The height in the tree.
+ * @page_index: The page index.
+ * @data_vio: The data vio.
+ * @map: The block map.
+ * @map: The block map.
+ * @cursor: The cursor to complete.
+ * @cursor: A cursor tracking traversal progress.
+ * @waiter: The parent of the cursor to launch.
+ * @map: The block map.
+ * @root_index: The tree root index.
+ * @map: The block map.
+ * @map: The block map.
+ * @zone_number: The zone to initialize.
+ * @cache_size: The total block map cache size.
+ * @data_vio: The data vio.
+ * @data_vio: The data vio.
... (truncated)
```

### File: `drivers/md/dm-vdo/completion.c`

**Changed lines:**
```diff
+ * @completion: The completion to update.
+ * @result: The result to set.
+ * @completion: The completion to launch.
+ * @completion: The completion to requeue.
+ * @callback_thread_id: The thread on which to requeue the completion.
```

### File: `drivers/md/dm-vdo/data-vio.c`

**Changed lines:**
```diff
+ * @pool: The data_vio pool.
+ * @data_vio: The data_vio.
+ * @data_vio: The data_vio to launch.
+ * @lbn: The logical block number.
+ * @pool: The data_vio pool.
+ * @data_vio: The data_vio to initialize.
+ * @vdo: The vdo containing the data_vio.
+ * @pool: The data_vio pool to free.
+ * @pool: The data_vio pool.
+ * @bio: The bio to launch.
+ * @pool: The data_vio pool.
+ * @pool: The data_vio pool.
+ * @pool: The data_vio pool.
+ * @completion: The data_vio holding the lock.
+ * @completion: The data_vio holding the lock.
+ * @data_vio: The data_vio.
+ * @data_vio: The data_vio.
- *
+ * @data_vio: The data_vio.
+ * @data_vio: The data_vio.
+ * @data_vio: The data_vio.
+ * @completion: The data_vio doing the read.
+ * @completion: The data_vio doing the read.
+ * @completion: The data_vio.
+ * @completion: The data_vio.
+ * @data_vio: The data_vio.
-
+ * @completion: The data_vio.
+ *
+ * @bio: The bio to update.
+ * @completion: The data_vio.
+ * @completion: The data_vio.
+ * @completion: The data_vio.
+ * @completion: The data_vio to continue.
```

### File: `drivers/md/dm-vdo/dedupe.c`

**Changed lines:**
```diff
+ * @waiter: The data_vio's waiter link.
+ * @context: The new hash lock.
- * @has_claim: true if the data_vio already has claimed an increment from the duplicate lock.
+ * @has_claim: True if the data_vio already has claimed an increment from the duplicate lock.
- * @agent_is_done: true only if the agent has already written or deduplicated against its data.
+ * @agent_is_done: True only if the agent has already written or deduplicated against its data.
- * @zones: the hash zones.
- * @timeouts: the number of newly timed out requests.
+ * @zones: The hash zones.
+ * @timeouts: The number of newly timed out requests.
+ * @context: Not used.
+ * @completion: The completion for the suspend operation.
-/**
- * initiate_drain() - Initiate a drain.
- *
- * Implements vdo_admin_initiator_fn.
- */
+/** Implements vdo_admin_initiator_fn. */
-/**
- * drain_hash_zone() - Drain a hash zone.
- *
- * Implements vdo_zone_action_fn.
- */
+/** Implements vdo_zone_action_fn. */
+ * @context: Not used.
+ * @parent: The completion for the resume operation.
-/**
- * resume_hash_zone() - Resume a hash zone.
- *
- * Implements vdo_zone_action_fn.
- */
+/** Implements vdo_zone_action_fn. */
- * @tally: The tally
+ * @tally: The tally.
- * @zones: The hash zones to query
- * @stats: A structure to store the statistics
+ * @zones: The hash zones to query.
+ * @stats: A structure to store the statistics.
- * @zone: the hash zone
+ * @zone: The hash zone.
- * Return: A dedupe_context or NULL if none are available
+ * Return: A dedupe_context or NULL if none are available.
```

### File: `drivers/md/dm-vdo/dm-vdo-target.c`

**Changed lines:**
```diff
+ * @vdo: The vdo.
- * @vdo: The on which an admin operation is being performed
+ * @vdo: The vdo on which an admin operation is being performed.
- * Return: The current phase
+ * Return: The current phase.
```

### File: `drivers/md/dm-vdo/encodings.c`

**Changed lines:**
```diff
+ * @root_count: The number of block map roots.
+ * @old_sizes: The sizes of the old tree segments.
+ * @new_sizes: The sizes of the new tree segments.
+ * @buffer: A buffer to store the encoding.
+ * @offset: The offset in the buffer at which to encode.
+ * @state: The recovery journal state to encode.
+ * @offset: The offset to start decoding from.
+ * @buffer: A buffer to store the encoding.
+ * @offset: The offset in the buffer at which to encode.
+ * @state: The slab depot state to encode.
+ * @buffer: The buffer being decoded.
+ * @offset: The offset to start decoding from.
+ * @state: A pointer to a slab depot state to hold the decoded result.
+ * @buffer: The buffer being decoded.
+ * @offset: The offset to start decoding from.
+ * @component: The vdo component structure to decode into.
- * @geometry: The vdo geometry
+ * @geometry: The vdo geometry.
- * @geometry: The vdo geometry
+ * @geometry: The vdo geometry.
+ * @buffer: A buffer to store the encoding.
+ * @offset: The offset into the buffer to start the encoding.
+ * @states: The component states to encode.
+ * @buffer: A buffer to store the encoding.
+ * @states: The component states to encode.
+ * @buffer: The buffer to decode from.
```

### File: `drivers/md/dm-vdo/flush.c`

**Changed lines:**
```diff
-/**
- * initiate_drain() - Initiate a drain.
- *
- * Implements vdo_admin_initiator_fn.
- */
+/** Implements vdo_admin_initiator_fn. */
```

### File: `drivers/md/dm-vdo/funnel-workqueue.c`

**Changed lines:**
```diff
+ * @thread_name_prefix: A prefix for the thread names to identify them as a vdo thread.
+ * @name: A base name to identify this queue.
+ * @owner: The vdo_thread structure to manage this queue.
+ * @type: The type of queue to create.
+ * @thread_count: The number of actual threads handling this queue.
+ * @thread_privates: An array of private contexts, one for each thread; may be NULL.
+ * @queue_ptr: A pointer to return the new work queue.
```

### File: `drivers/md/dm-vdo/io-submitter.c`

**Changed lines:**
```diff
+ * @completion: The vio to submit.
- * Return: bio  The head of the bio list to submit.
+ * Return: The head of the bio list to submit.
+ * @completion: The vio to submit.
- * Return: the vio to merge to, NULL if no merging is possible.
+ * Return: The vio to merge to, NULL if no merging is possible.
- * Return: whether or not the vio was merged.
+ * Return: Whether or not the vio was merged.
- * @data_vio: the data_vio for which to issue I/O.
+ * @data_vio: The data_vio for which to issue I/O.
- * @vio: the vio for which to issue I/O
- * @physical: the physical block number to read or write
- * @callback: the bio endio function which will be called after the I/O completes
- * @error_handler: the handler for submission or I/O errors (may be NULL)
- * @operation: the type of I/O to perform
- * @data: the buffer to read or write (may be NULL)
- * @size: the I/O amount in bytes
+ * @vio: The vio for which to issue I/O.
+ * @physical: The physical block number to read or write.
+ * @callback: The bio endio function which will be called after the I/O completes.
+ * @error_handler: The handler for submission or I/O errors; may be NULL.
+ * @operation: The type of I/O to perform.
+ * @data: The buffer to read or write; may be NULL.
+ * @size: The I/O amount in bytes.
- * @io_submitter: The I/O submitter data to tear down (may be NULL).
+ * @io_submitter: The I/O submitter data to tear down; may be NULL.
```

### File: `drivers/md/dm-vdo/logical-zone.c`

**Changed lines:**
```diff
-/**
- * initiate_drain() - Initiate a drain.
- *
- * Implements vdo_admin_initiator_fn.
- */
+/** Implements vdo_admin_initiator_fn. */
-/**
- * drain_logical_zone() - Drain a logical zone.
- *
- * Implements vdo_zone_action_fn.
- */
+/** Implements vdo_zone_action_fn. */
-/**
- * resume_logical_zone() - Resume a logical zone.
- *
- * Implements vdo_zone_action_fn.
- */
+/** Implements vdo_zone_action_fn. */
- * @zone: The zone to dump
+ * @zone: The zone to dump.
```

### File: `drivers/md/dm-vdo/packer.c`

**Changed lines:**
```diff
- * @mapping_state [in] The mapping state for the look up.
- * @compressed_block [in] The compressed block that was read from disk.
- * @fragment_offset [out] The offset of the fragment within a compressed block.
- * @fragment_size [out] The size of the fragment.
+ * @mapping_state: The mapping state describing the fragment.
+ * @block: The compressed block that was read from disk.
+ * @fragment_offset: The offset of the fragment within the compressed block.
+ * @fragment_size: The size of the fragment.
+ * @slot: The slot number in the compressed block.
-/**
- * initiate_drain() - Initiate a drain.
- *
- * Implements vdo_admin_initiator_fn.
- */
+/** Implements vdo_admin_initiator_fn. */
```

### File: `drivers/md/dm-vdo/physical-zone.c`

**Changed lines:**
```diff
- * Return: true if the lock is a read lock.
+ * Return: True if the lock is a read lock.
+ * @compressed_write: True if the written block was a compressed block.
- * Return: true if a block was allocated, if not the data_vio will have been dispatched so the
+ * Return: True if a block was allocated, if not the data_vio will have been dispatched so the
```

### File: `drivers/md/dm-vdo/recovery-journal.c`

**Changed lines:**
```diff
- * Return: true if the journal zone is locked.
+ * Return: True if the journal zone is locked.
- * Return: true if the block has any uncommitted entries.
+ * Return: True if the block has any uncommitted entries.
- * Return: true if the block has no entries.
+ * Return: True if the block has no entries.
- * Return: true if the block is full.
+ * Return: True if the block is full.
+ * @waiter: The data_vio waiting on journal activity.
+ * @context: The result of the journal operation.
- * Return: true if any block has a waiter.
+ * Return: True if any block has a waiter.
- * Return: true if the lock counter was not notifying and hence the suspend was efficacious.
+ * Return: True if the lock counter was not notifying and hence the suspend was efficacious.
- * Return: the head of the journal.
+ * Return: The head of the journal.
- * Return: the number of recovery journal blocks usable for entries.
+ * Return: The number of recovery journal blocks usable for entries.
+ * @waiter: The data_vio.
+ * @context: The recovery journal block.
+ * @waiter: The data_vio waiting on a journal write.
+ * @context: A pointer to the recovery journal.
+ * @waiter: The recovery journal block to write.
+ * @context: Not used.
-/**
- * initiate_drain() - Initiate a drain.
- *
- * Implements vdo_admin_initiator_fn.
- */
+/** Implements vdo_admin_initiator_fn. */
```

### File: `drivers/md/dm-vdo/slab-depot.c`

**Changed lines:**
```diff
- * @journal: vdo_slab journal to retrieve from.
+ * @journal: The vdo_slab journal to retrieve from.
- * Return: true if the tail block is full.
+ * Return: True if the tail block is full.
+ * @slab: The slab to check.
- * Return: true if the slab's journal has never been modified.
+ * Return: True if the slab's journal has never been modified.
+ * @allocator: The allocator to check.
- * @slab: The slab whose entry is to be updated
+ * @slab: The slab whose entry is to be updated.
+ * @slab: The slab to reopen.
- *
- * Exposed for unit tests.
- * Return: true if the entry was added immediately.
+ * Return: True if the entry was added immediately.
- * Return: true if the journal must be reaped.
+ * Return: True if the journal must be reaped.
+ * @slab: The slab containing the references.
+ * @index: The index of the physical block.
- * @incremented: true if the free block count went up.
+ * @slab: The slab.
+ * @incremented: True if the free block count went up.
+ * @slab: The slab.
-	/* Unit tests have slabs with only one reference block (and it's a runt). */
- *                           a slab,
+ *                           a slab.
+ * @slab: The slab.
- * Return: true unless the cursor was at the last reference block.
+ * Return: True unless the cursor was at the last reference block.
+ * @depot: The slab depot.
+ * @pbn: The physical block number to adjust.
+ * @operation: The type opf operation.
- * Exposed for unit testing.
- *
- * Return: true if a free block was found in the specified range.
+ * Return: True if a free block was found in the specified range.
- * Return: true if an unreferenced counter was found.
+ * Return: True if an unreferenced counter was found.
- * Return: true if an unreferenced counter was found.
+ * Return: True if an unreferenced counter was found.
+ * @slab: The slab.
+ * @block_number: The index for the physical block to reference.
+ * @slab: The slab.
- * @input: A word to examine the bytes of
- * @match: The byte value sought
+ * @input: A word to examine the bytes of.
+ * @match: The byte value sought.
- * Return: 1 in each byte when the corresponding input byte matched, 0 otherwise
+ * Return: 1 in each byte when the corresponding input byte matched, 0 otherwise.
- * @counters: the array of counters from a metadata block
... (truncated)
```

### File: `drivers/md/dm-vdo/vdo.c`

**Changed lines:**
```diff
+ * @counts: The number and types of threads to create.
+ * @config: The thread_config to initialize.
+ * @vdo: The vdo.
- * Return: true if the vdo is read-only.
+ * Return: True if the vdo is read-only.
- * Return: true if the vdo is in read-only mode.
+ * Return: True if the vdo is in read-only mode.
- * Return: true if the vdo is in recovery mode.
+ * Return: True if the vdo is in recovery mode.
```

### File: `drivers/md/dm-vdo/vdo.h`

**Changed lines:**
```diff
+ * @vdo: The vdo to match.
+ * @context: A parameter for the filter to use.
- * A filter function returns false if the vdo doesn't match.
+ * Return: True if the vdo matches the filter criteria, false if it doesn't.
```

### File: `drivers/md/dm-vdo/vio.c`

**Changed lines:**
```diff
+ * @pool: The vio pool.
- * Return: true if the pool is busy.
+ * Return: True if the pool is busy.
```

### File: `drivers/md/dm-vdo/vio.h`

**Changed lines:**
```diff
- *
- * Return: The result of the current operation.
+ * @result: The result of the current operation.
+ * @vio: The vio to continue.
+ * @callback: The next operation for this vio.
+ * @thread: Which thread to run the next operation on.
```

### File: `drivers/md/dm-mpath.c`

**Changed lines:**
```diff
-#define MPATHF_RETAIN_ATTACHED_HW_HANDLER 3	/* If there's already a hw_handler present, don't change it. */
+/* MPATHF_RETAIN_ATTACHED_HW_HANDLER no longer has any effect */
-	if (m->queue_mode == DM_TYPE_NONE) {
+	if (m->queue_mode == DM_TYPE_NONE)
-	} else if (m->queue_mode == DM_TYPE_BIO_BASED) {
+	else if (m->queue_mode == DM_TYPE_BIO_BASED)
-		/*
-		 * bio-based doesn't support any direct scsi_dh management;
-		 * it just discovers if a scsi_dh is attached.
-		 */
-		set_bit(MPATHF_RETAIN_ATTACHED_HW_HANDLER, &m->flags);
-	}
-	if (mpath_double_check_test_bit(MPATHF_RETAIN_ATTACHED_HW_HANDLER, m)) {
-retain:
-		if (*attached_handler_name) {
-			/*
-			 * Clear any hw_handler_params associated with a
-			 * handler that isn't already attached.
-			 */
-			if (m->hw_handler_name && strcmp(*attached_handler_name, m->hw_handler_name)) {
-				kfree(m->hw_handler_params);
-				m->hw_handler_params = NULL;
-			}
-
-			/*
-			 * Reset hw_handler_name to match the attached handler
-			 *
-			 * NB. This modifies the table line to show the actual
-			 * handler instead of the original table passed in.
-			 */
-			kfree(m->hw_handler_name);
-			m->hw_handler_name = *attached_handler_name;
-			*attached_handler_name = NULL;
+	if (*attached_handler_name) {
+		/*
+		 * Clear any hw_handler_params associated with a
+		 * handler that isn't already attached.
+		 */
+		if (m->hw_handler_name && strcmp(*attached_handler_name,
+						 m->hw_handler_name)) {
+			kfree(m->hw_handler_params);
+			m->hw_handler_params = NULL;
+
+		/*
+		 * Reset hw_handler_name to match the attached handler
+		 *
+		 * NB. This modifies the table line to show the actual
+		 * handler instead of the original table passed in.
+		 */
+		kfree(m->hw_handler_name);
... (truncated)
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
+M:	Benjamin Marzinski <bmarzins@redhat.com>
```

### File: `drivers/md/dm-thin.c`

**Changed lines:**
```diff
-static int issue_discard(struct discard_op *op, dm_block_t data_b, dm_block_t data_e)
+static void issue_discard(struct discard_op *op, dm_block_t data_b, dm_block_t data_e)
-	return __blkdev_issue_discard(tc->pool_dev->bdev, s, len, GFP_NOIO, &op->bio);
+	__blkdev_issue_discard(tc->pool_dev->bdev, s, len, GFP_NOIO, &op->bio);
-		r = issue_discard(&op, b, e);
-		if (r)
-			goto out;
+		issue_discard(&op, b, e);
-		r = issue_discard(&op, m->data_block, data_end);
-		end_discard(&op, r);
+		issue_discard(&op, m->data_block, data_end);
+		end_discard(&op, 0);
```

### File: `drivers/md/dm-exception-store.h`

**Changed lines:**
```diff
-	struct hlist_bl_node hash_list;
+	struct hlist_node hash_list;
```

### File: `drivers/md/dm-snap.c`

**Changed lines:**
```diff
+struct dm_hlist_head {
+	struct hlist_head head;
+	spinlock_t lock;
+};
+
-	struct hlist_bl_head *table;
+	struct dm_hlist_head *table;
-	struct hlist_bl_head *complete_slot;
-	struct hlist_bl_head *pending_slot;
+	spinlock_t *complete_slot;
+	spinlock_t *pending_slot;
-	lock->complete_slot = &complete->table[exception_hash(complete, chunk)];
-	lock->pending_slot = &pending->table[exception_hash(pending, chunk)];
+	lock->complete_slot = &complete->table[exception_hash(complete, chunk)].lock;
+	lock->pending_slot = &pending->table[exception_hash(pending, chunk)].lock;
-	hlist_bl_lock(lock->complete_slot);
-	hlist_bl_lock(lock->pending_slot);
+	spin_lock_nested(lock->complete_slot, 1);
+	spin_lock_nested(lock->pending_slot, 2);
-	hlist_bl_unlock(lock->pending_slot);
-	hlist_bl_unlock(lock->complete_slot);
+	spin_unlock(lock->pending_slot);
+	spin_unlock(lock->complete_slot);
-	et->table = kvmalloc_array(size, sizeof(struct hlist_bl_head),
+	et->table = kvmalloc_array(size, sizeof(struct dm_hlist_head),
-	for (i = 0; i < size; i++)
-		INIT_HLIST_BL_HEAD(et->table + i);
+	for (i = 0; i < size; i++) {
+		INIT_HLIST_HEAD(&et->table[i].head);
+		spin_lock_init(&et->table[i].lock);
+	}
-	struct hlist_bl_head *slot;
+	struct dm_hlist_head *slot;
-	struct hlist_bl_node *pos, *n;
+	struct hlist_node *pos;
-		hlist_bl_for_each_entry_safe(ex, pos, n, slot, hash_list) {
+		hlist_for_each_entry_safe(ex, pos, &slot->head, hash_list) {
+			hlist_del(&ex->hash_list);
-	hlist_bl_del(&e->hash_list);
+	hlist_del(&e->hash_list);
-	struct hlist_bl_head *slot;
-	struct hlist_bl_node *pos;
+	struct hlist_head *slot;
-	slot = &et->table[exception_hash(et, chunk)];
-	hlist_bl_for_each_entry(e, pos, slot, hash_list)
+	slot = &et->table[exception_hash(et, chunk)].head;
+	hlist_for_each_entry(e, slot, hash_list)
-	struct hlist_bl_head *l;
-	struct hlist_bl_node *pos;
+	struct hlist_head *l;
... (truncated)
```

### File: `drivers/md/dm-raid.c`

**Changed lines:**
```diff
+			if (!rs->raid_type)
+				return -EINVAL;
```

### File: `drivers/md/dm-log-writes.c`

**Changed lines:**
```diff
+	set_freezable();
```

### File: `Documentation/admin-guide/device-mapper/dm-raid.rst`

**Changed lines:**
```diff
-  raid5_n 	RAID5 with dedicated last parity disk supporting takeover
+  raid5_n 	RAID5 with dedicated last parity disk supporting takeover from/to raid1
-		- Transitory layout
+		- Transitory layout for takeover from/to raid1
-		  layout for takeover from/to raid4/raid5_n
-  raid6_la_6	Same as "raid_la" plus dedicated last Q-syndrome disk
+		  layout for takeover from/to raid0/raid4/raid5_n
+  raid6_la_6	Same as "raid_la" plus dedicated last Q-syndrome disk supporting takeover from/to raid5
-		RAID levels 4/5/6 allow for addition of devices (metadata
-		and data device tuple), raid10_near and raid10_offset only
-		allow for device addition. raid10_far does not support any
+		RAID levels 4/5/6 allow for addition and removal of devices
+                (metadata and data device tuple), raid10_near and raid10_offset
+                only allow for device addition. raid10_far does not support any
+Takeover/Reshape Support
+------------------------
+The target natively supports these two types of MDRAID conversions:
+
+o Takeover: Converts an array from one RAID level to another
+
+o Reshape: Changes the internal layout while maintaining the current RAID level
+
+Each operation is only valid under specific constraints imposed by the existing array's layout and configuration.
+
+
+Takeover:
+linear -> raid1 with N >= 2 mirrors
+raid0 -> raid4 (add dedicated parity device)
+raid0 -> raid5 (add dedicated parity device)
+raid0 -> raid10 with near layout and N >= 2 mirror groups (raid0 stripes have to become first member within mirror groups)
+raid1 -> linear
+raid1 -> raid5 with 2 mirrors
+raid4 -> raid5 w/ rotating parity
+raid5 with dedicated parity device -> raid4
+raid5 -> raid6 (with dedicated Q-syndrome)
+raid6 (with dedicated Q-syndrome) -> raid5
+raid10 with near layout and even number of disks -> raid0 (select any in-sync device from each mirror group)
+
+Reshape:
+linear: not possible
+raid0:  not possible
+raid1:  change number of mirrors
+raid4:  add and remove stripes (minimum 3), change stripesize
+raid5:  add and remove stripes (minimum 3, special case 2 for raid1 takeover), change rotating parity algorithms, change stripesize
+raid6:  add and remove stripes (minimum 4), change rotating syndrome algorithms, change stripesize
+raid10 near:   add stripes (minimum 4), change stripesize, no stripe removal possible, change to offset layout
+raid10 offset: add stripes, change stripesize, no stripe removal possible, change to near layout
+raid10 far:    not possible
+
+Table line examples:
... (truncated)
```

### File: `drivers/md/dm-pcache/cache.c`

**Changed lines:**
```diff
+	cache->info_index = (cache->info_index + 1) % PCACHE_META_INDEX_MAX;
-
-	cache->info_index = (cache->info_index + 1) % PCACHE_META_INDEX_MAX;
+	pmem_wmb();
+	*index = (*index + 1) % PCACHE_META_INDEX_MAX;
+
-
-	*index = (*index + 1) % PCACHE_META_INDEX_MAX;
```

### File: `drivers/md/dm-pcache/cache_segment.c`

**Changed lines:**
```diff
+	cache_seg->info_index = (cache_seg->info_index + 1) % PCACHE_META_INDEX_MAX;
+
-
-	cache_seg->info_index = (cache_seg->info_index + 1) % PCACHE_META_INDEX_MAX;
+	cache_seg->gen_index = (cache_seg->gen_index + 1) % PCACHE_META_INDEX_MAX;
+
-
-	cache_seg->gen_index = (cache_seg->gen_index + 1) % PCACHE_META_INDEX_MAX;
```

### File: `drivers/md/dm-pcache/cache.c`

**Changed lines:**
```diff
-	return cache->cache_info_addr + cache->info_index;
+	return (struct pcache_cache_info *)((char *)cache->cache_info_addr +
+						(size_t)cache->info_index * PCACHE_CACHE_INFO_SIZE);
+		cache->info_index = ((char *)cache_info_addr - (char *)cache->cache_info_addr) / PCACHE_CACHE_INFO_SIZE;
+
```

### File: `drivers/md/dm-pcache/cache_segment.c`

**Changed lines:**
```diff
-	cache_seg->info_index = cache_seg_info_addr - cache_seg_info_addr_base;
+
+	cache_seg->info_index =
+		((char *)cache_seg_info_addr - (char *)cache_seg_info_addr_base) /
+		PCACHE_SEG_INFO_SIZE;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1524af3685b35feac76662cc551cbc37bd14775f

### Commit Message
```
[PATCH] ocfs2: validate inline data i_size during inode read

When reading an inode from disk, ocfs2_validate_inode_block() performs
various sanity checks but does not validate the size of inline data.  If
the filesystem is corrupted, an inode's i_size can exceed the actual
inline data capacity (id_count).

This causes ocfs2_dir_foreach_blk_id() to iterate beyond the inline data
buffer, triggering a use-after-free when accessing directory entries from
freed memory.

In the syzbot report:
  - i_size was 1099511627576 bytes (~1TB)
  - Actual inline data capacity (id_count) is typically <256 bytes
  - A garbage rec_len (54648) caused ctx->pos to jump out of bounds
  - This triggered a UAF in ocfs2_check_dir_entry()

Fix by adding a validation check in ocfs2_validate_inode_block() to ensure
inodes with inline data have i_size <= id_count.  This catches the
corruption early during inode read and prevents all downstream code from
operating on invalid data.

Link: https://lkml.kernel.org/r/20251212052132.16750-1-kartikey406@gmail.com
Signed-off-by: Deepanshu Kartikey <kartikey406@gmail.com>
Reported-by: syzbot+c897823f699449cc3eb4@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=c897823f699449cc3eb4
Tested-by: syzbot+c897823f699449cc3eb4@syzkaller.appspotmail.com
Link: https://lore.kernel.org/all/20251211115231.3560028-1-kartikey406@gmail.com/T/ [v1]
Link: https://lore.kernel.org/all/20251212040400.6377-1-kartikey406@gmail.com/T/ [v2]
Reviewed-by: Joseph Qi <joseph.qi@linux.alibaba.com>
Cc: Mark Fasheh <mark@fasheh.com>
Cc: Joel Becker <jlbec@evilplan.org>
Cc: Junxiao Bi <junxiao.bi@oracle.com>
Cc: Changwei Ge <gechangwei@live.cn>
Cc: Jun Piao <piaojun@huawei.com>
Cc: Heming Zhao <heming.zhao@suse.com>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 fs/ocfs2/inode.c | 25 +++++++++++++++++++------
 1 file changed, 19 insertions(+), 6 deletions(-)
```

### File: `fs/ocfs2/inode.c`

**Changed lines:**
```diff
-	if ((le16_to_cpu(di->i_dyn_features) & OCFS2_INLINE_DATA_FL) &&
-	    le32_to_cpu(di->i_clusters)) {
-		rc = ocfs2_error(sb, "Invalid dinode %llu: %u clusters\n",
-				 (unsigned long long)bh->b_blocknr,
-				 le32_to_cpu(di->i_clusters));
-		goto bail;
+	if (le16_to_cpu(di->i_dyn_features) & OCFS2_INLINE_DATA_FL) {
+		struct ocfs2_inline_data *data = &di->id2.i_data;
+
+		if (le32_to_cpu(di->i_clusters)) {
+			rc = ocfs2_error(sb,
+					 "Invalid dinode %llu: %u clusters\n",
+					 (unsigned long long)bh->b_blocknr,
+					 le32_to_cpu(di->i_clusters));
+			goto bail;
+		}
+
+		if (le64_to_cpu(di->i_size) > le16_to_cpu(data->id_count)) {
+			rc = ocfs2_error(sb,
+					 "Invalid dinode #%llu: inline data i_size %llu exceeds id_count %u\n",
+					 (unsigned long long)bh->b_blocknr,
+					 (unsigned long long)le64_to_cpu(di->i_size),
+					 le16_to_cpu(data->id_count));
+			goto bail;
+		}
```
