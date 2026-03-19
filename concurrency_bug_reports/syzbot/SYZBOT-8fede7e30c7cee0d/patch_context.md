# Patch Context: SYZBOT-8fede7e30c7cee0d

## Section 1
- **Source**: https://github.com/bvanassche/linux/commit/a5f35387ebdcd9b65cc4a4e5e17e980c7a4cea6f

### Commit Message
```
[PATCH] block: Fix a race between reading and freeing partition
 information

Since the disk->part_tbl xarray is protected by RCU and since the RCU
rules require a barrier between clearing a pointer and freeing it, insert
an rcu_barrier() call in delete_partition().

Cc: Christoph Hellwig <hch@lst.de>
Cc: Tejun Heo <tj@kernel.org>
Fixes: a33df75c6328 ("block: use an xarray for disk->part_tbl")
Reported-by: syzbot+8fede7e30c7cee0de139@syzkaller.appspotmail.com
Signed-off-by: Bart Van Assche <bvanassche@acm.org>
---
 block/partitions/core.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
+	/* RCU barrier between xa_erase() and put_device() for @part. */
+	rcu_barrier();
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e82fc7855749aa197740a60ef22c492c41ea5d5f

### Commit Message
```
[PATCH] block: don't create too many partitions

Commit a33df75c6328 ("block: use an xarray for disk->part_tbl") drops the
check on max supported number of partitionsr, and allows partition with
bigger partition numbers to be added. However, ->bd_partno is defined as
u8, so partition index of xarray table may not match with ->bd_partno.
Then delete_partition() may delete one unmatched partition, and caused
use-after-free.

Reviewed-by: Bart Van Assche <bvanassche@acm.org>
Reported-by: syzbot+8fede7e30c7cee0de139@syzkaller.appspotmail.com
Fixes: a33df75c6328 ("block: use an xarray for disk->part_tbl")
Signed-off-by: Ming Lei <ming.lei@redhat.com>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/partitions/core.c | 7 +++++++
 1 file changed, 7 insertions(+)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
+	/*
+	 * disk_max_parts() won't be zero, either GENHD_FL_EXT_DEVT is set
+	 * or 'minors' is passed to alloc_disk().
+	 */
+	if (partno >= disk_max_parts(disk))
+		return ERR_PTR(-EINVAL);
+
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0d02ec6b3136c73c09e7859f0d0e4e2c4c07b49b

### Commit Message
```
[PATCH] Linux 5.12-rc4

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc3
+EXTRAVERSION = -rc4
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a33df75c6328bf40078b35f2040d8e54d574c357

### Commit Message
```
[PATCH] block: use an xarray for disk->part_tbl

Now that no fast path lookups in the partition table are left, there is
no point in micro-optimizing the data structure for it.  Just use a bog
standard xarray.

Signed-off-by: Christoph Hellwig <hch@lst.de>
Acked-by: Tejun Heo <tj@kernel.org>
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/blk-settings.c    |   2 +-
 block/blk.h             |   1 -
 block/genhd.c           | 163 +++-------------------------------------
 block/partitions/core.c |  31 ++------
 include/linux/genhd.h   |  18 +----
 5 files changed, 22 insertions(+), 193 deletions(-)
```

### File: `block/blk-settings.c`

**Changed lines:**
```diff
-		    disk_has_partitions(disk))
+		    !xa_empty(&disk->part_tbl))
```

### File: `block/blk.h`

**Changed lines:**
```diff
-int disk_expand_part_tbl(struct gendisk *disk, int target);
```

### File: `block/genhd.c`

**Changed lines:**
```diff
-static struct block_device *__disk_get_part(struct gendisk *disk, int partno)
-{
-	struct disk_part_tbl *ptbl = rcu_dereference(disk->part_tbl);
-
-	if (unlikely(partno < 0 || partno >= ptbl->len))
-		return NULL;
-	return rcu_dereference(ptbl->part[partno]);
-}
-
-	struct disk_part_tbl *ptbl;
+	struct block_device *part;
+	unsigned long idx;
-	/* get part_tbl */
-	ptbl = rcu_dereference(piter->disk->part_tbl);
-
-	/* iterate to the next partition */
-	for (; piter->idx != ptbl->len; piter->idx += 1) {
-		struct block_device *part;
-
-		part = rcu_dereference(ptbl->part[piter->idx]);
-		if (!part)
-			continue;
-		piter->part = bdgrab(part);
-		if (!piter->part)
-			continue;
+	xa_for_each_start(&piter->disk->part_tbl, idx, part, piter->idx) {
-		      piter->idx == 0)) {
-			bdput(piter->part);
-			piter->part = NULL;
+		      piter->idx == 0))
-		}
-		piter->idx += 1;
+		piter->idx = idx + 1;
-
-/**
- * disk_has_partitions
- * @disk: gendisk of interest
- *
- * Walk through the partition table and check if valid partition exists.
- *
- * CONTEXT:
- * Don't care.
- *
- * RETURNS:
- * True if the gendisk has at least one valid non-zero size partition.
- * Otherwise false.
- */
-bool disk_has_partitions(struct gendisk *disk)
-{
-	struct disk_part_tbl *ptbl;
... (truncated)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
-	struct gendisk *disk = part->bd_disk;
-	struct disk_part_tbl *ptbl =
-		rcu_dereference_protected(disk->part_tbl, 1);
-
-	rcu_assign_pointer(ptbl->part[part->bd_partno], NULL);
-	rcu_assign_pointer(ptbl->last_lookup, NULL);
-
+	xa_erase(&part->bd_disk->part_tbl, part->bd_partno);
-	struct disk_part_tbl *ptbl;
-	err = disk_expand_part_tbl(disk, partno);
-	if (err)
-		return ERR_PTR(err);
-	ptbl = rcu_dereference_protected(disk->part_tbl, 1);
-
-	if (ptbl->part[partno])
+	if (xa_load(&disk->part_tbl, partno))
+	err = xa_insert(&disk->part_tbl, partno, bdev, GFP_KERNEL);
+	if (err)
+		goto out_del;
-	rcu_assign_pointer(ptbl->part[partno], bdev);
-	int ret = -EAGAIN, p, highest;
+	int ret = -EAGAIN, p;
-	/*
-	 * Detect the highest partition number and preallocate disk->part_tbl.
-	 * This is an optimization and not strictly necessary.
-	 */
-	for (p = 1, highest = 0; p < state->limit; p++)
-		if (state->parts[p].size)
-			highest = p;
-	disk_expand_part_tbl(disk, highest);
-
```

### File: `include/linux/genhd.h`

**Changed lines:**
```diff
+#include <linux/xarray.h>
-struct disk_part_tbl {
-	struct rcu_head rcu_head;
-	int len;
-	struct block_device __rcu *last_lookup;
-	struct block_device __rcu *part[];
-};
-
-	/* Array of pointers to partitions indexed by partno.
-	 * Protected with matching bdev lock but stat and other
-	 * non-critical accesses use RCU.  Always access through
-	 * helpers.
-	 */
-	struct disk_part_tbl __rcu *part_tbl;
+	struct xarray part_tbl;
-	int			idx;
+	unsigned long		idx;
-extern bool disk_has_partitions(struct gendisk *disk);
```

## Section 5
- **Source**: https://github.com/ming1/linux/commit/c47a2e7439bac620364a2add84af139015c542d1

### Commit Message
```
[PATCH] block: not create too many partitions

Signed-off-by: Ming Lei <ming.lei@redhat.com>
---
 block/partitions/core.c | 4 ++++
 1 file changed, 4 insertions(+)
```

### File: `block/partitions/core.c`

**Changed lines:**
```diff
+	/* disk_max_parts() is zero during initialization, ignore if so */
+	if (disk_max_parts(disk) && (partno + 1) > disk_max_parts(disk))
+		return ERR_PTR(-EINVAL);
+
```

## Section 6
- **Source**: https://github.com/ming1/linux/commit/ee788c3083b6455a335d095535e0812e61007d97

### Commit Message
```
[PATCH] block: fix use-after-free in disk_part_iter_next

Signed-off-by: Ming Lei <ming.lei@redhat.com>
---
 block/genhd.c | 13 +++++++------
 1 file changed, 7 insertions(+), 6 deletions(-)
```

### File: `block/genhd.c`

**Changed lines:**
```diff
-		if (!bdev_nr_sectors(part) &&
-		    !(piter->flags & DISK_PITER_INCL_EMPTY) &&
-		    !(piter->flags & DISK_PITER_INCL_EMPTY_PART0 &&
-		      piter->idx == 0))
-			continue;
-
+		if (!bdev_nr_sectors(piter->part) &&
+		    !(piter->flags & DISK_PITER_INCL_EMPTY) &&
+		    !(piter->flags & DISK_PITER_INCL_EMPTY_PART0 &&
+		      piter->idx == 0)) {
+			bdput(piter->part);
+			continue;
+		}
```
