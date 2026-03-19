# Patch Context: SYZBOT-9dd7dbb1a4b915de

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e48e99b6edf41c69c5528aa7ffb2daf3c59ee105

### Commit Message
```
[PATCH 1/5] spufs: fix a leak on spufs_new_file() failure

It's called from spufs_fill_dir(), and caller of that will do
spufs_rmdir() in case of failure.  That does remove everything
we'd managed to create, but... the problem dentry is still
negative.  IOW, it needs to be explicitly dropped.

Fixes: 3f51dd91c807 "[PATCH] spufs: fix spufs_fill_dir error path"
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 arch/powerpc/platforms/cell/spufs/inode.c | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

### File: `arch/powerpc/platforms/cell/spufs/inode.c`

**Changed lines:**
```diff
-		if (ret)
+		if (ret) {
+			dput(dentry);
+		}
```

### File: `arch/powerpc/platforms/cell/spufs/gang.c`

**Changed lines:**
```diff
+	gang->alive = 1;
```

### File: `arch/powerpc/platforms/cell/spufs/inode.c`

**Changed lines:**
```diff
+static void unuse_gang(struct dentry *dir)
+{
+	struct inode *inode = dir->d_inode;
+	struct spu_gang *gang = SPUFS_I(inode)->i_gang;
+
+	if (gang) {
+		bool dead;
+
+		inode_lock(inode); // exclusion with spufs_create_context()
+		dead = !--gang->alive;
+		inode_unlock(inode);
+
+		if (dead)
+			simple_recursive_removal(dir, NULL);
+	}
+}
+
+	unuse_gang(dir->d_parent);
-	struct spu_gang *gang;
+	struct spu_gang *gang = SPUFS_I(inode)->i_gang;
-	gang = NULL;
+	if (gang) {
+		if (!gang->alive)
+			return -ENOENT;
+		gang->alive++;
+	}
+
-		gang = SPUFS_I(inode)->i_gang;
+	if (ret && gang)
+		gang->alive--; // can't reach 0
+	dget(dentry);
+static int spufs_gang_close(struct inode *inode, struct file *file)
+{
+	unuse_gang(file->f_path.dentry);
+	return dcache_dir_close(inode, file);
+}
+
+static const struct file_operations spufs_gang_fops = {
+	.open		= dcache_dir_open,
+	.release	= spufs_gang_close,
+	.llseek		= dcache_dir_lseek,
+	.read		= generic_read_dir,
+	.iterate_shared	= dcache_readdir,
+	.fsync		= noop_fsync,
+};
+
-	filp->f_op = &simple_dir_operations;
+	filp->f_op = &spufs_gang_fops;
-		if (ret < 0) {
-			int err = simple_rmdir(inode, dentry);
... (truncated)
```

### File: `arch/powerpc/platforms/cell/spufs/spufs.h`

**Changed lines:**
```diff
+
+	int alive;
```

### File: `arch/powerpc/platforms/cell/spufs/inode.c`

**Changed lines:**
```diff
-	if (ret)
+	if (ret) {
+		if (neighbor)
+			put_spu_context(neighbor);
+	}
```

### File: `drivers/infiniband/hw/qib/qib_fs.c`

**Changed lines:**
```diff
+		dput(dentry);
```

### File: `arch/s390/hypfs/hypfs_diag_fs.c`

**Changed lines:**
```diff
+	if (IS_ERR(cpu_dir))
+		return PTR_ERR(cpu_dir);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4bb08cf974c54adc321b8505ce82720c2a15c451

### Commit Message
```
[PATCH] loop: move lo_set_size() out of queue freeze

It isn't necessary to freeze queue for updating disk size given submit_bio()
doesn't grab queue usage counter for checking eod.

Also many driver won't freeze queue for calling set_capacity_and_notify().

Move lo_set_size() out of queue freeze for fixing many lockdep warning
report.

Link: https://lore.kernel.org/linux-block/67ea99e0.050a0220.3c3d88.0042.GAE@google.com/
Reported-by: syzbot+9dd7dbb1a4b915dee638@syzkaller.appspotmail.com
Signed-off-by: Ming Lei <ming.lei@redhat.com>
Link: https://lore.kernel.org/r/20250611084938.108829-1-ming.lei@redhat.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 drivers/block/loop.c | 11 +++++------
 1 file changed, 5 insertions(+), 6 deletions(-)
```

### File: `drivers/block/loop.c`

**Changed lines:**
```diff
-	if (size_changed) {
-		loff_t new_size = get_size(lo->lo_offset, lo->lo_sizelimit,
-					   lo->lo_backing_file);
-		loop_set_size(lo, new_size);
-	}
-
+	if (!err && size_changed) {
+		loff_t new_size = get_size(lo->lo_offset, lo->lo_sizelimit,
+					   lo->lo_backing_file);
+		loop_set_size(lo, new_size);
+	}
```

## Section 3
- **Source**: https://github.com/ming1/linux/commit/665c7e6464073288665aa2d6c08ed6998dff4e99

### Commit Message
```
[PATCH] loop: replace freezing queue with quiesce & flush wq when
 changing loop specific setting

freeze queue is usually used for changing block layer generic setting, such
as logical block size, PI, ..., and it is enough to quiesce queue for
changing driver specific setting which is only visible & used in driver
IO submission code path.

So replace freezing queue with quiesce & flush wq when changing loop
specific setting which is only used in loop IO submission code path,
because quiesce queue & flush wq can drain in-flight submission and
make new setting visible in new submission after queue is unquiesced.

Remove the queue freeze warning in loop_update_dio(), since it is only
needed in loop_set_block_size(), where queue is froze obviously.

Fix reported lockdep from syszbot:

https://lore.kernel.org/linux-block/67ea99e0.050a0220.3c3d88.0042.GAE@google.com/

Reported-by: syzbot+9dd7dbb1a4b915dee638@syzkaller.appspotmail.com
Signed-off-by: Ming Lei <ming.lei@redhat.com>
---
 drivers/block/loop.c | 31 ++++++++++++++++++++++---------
 1 file changed, 22 insertions(+), 9 deletions(-)
```

### File: `drivers/block/loop.c`

**Changed lines:**
```diff
-	WARN_ON_ONCE(lo->lo_state == Lo_bound &&
-		     lo->lo_queue->mq_freeze_depth == 0);
+/*
+ * Quiesce the loop device, and typical use case is for changing loop
+ * specific setting, which is used in loop IO submission code path only
+ */
+static void loop_quiesce_dev(struct loop_device *lo)
+{
+	blk_mq_quiesce_queue(lo->lo_queue);
+
+	/* flush whole wq because workfn uses loop specific setting */
+	flush_workqueue(lo->workqueue);
+}
+
+static void loop_unquiesce_dev(struct loop_device *lo)
+{
+	blk_mq_unquiesce_queue(lo->lo_queue);
+}
+
-	unsigned int memflags;
-	memflags = blk_mq_freeze_queue(lo->lo_queue);
+	loop_quiesce_dev(lo);
-	blk_mq_unfreeze_queue(lo->lo_queue, memflags);
+	loop_unquiesce_dev(lo);
-	unsigned int memflags;
-	/* I/O needs to be drained before changing lo_offset or lo_sizelimit */
-	memflags = blk_mq_freeze_queue(lo->lo_queue);
+	/* loop needs to be quiesced before changing lo_offset or lo_sizelimit */
+	loop_quiesce_dev(lo);
-	blk_mq_unfreeze_queue(lo->lo_queue, memflags);
+	loop_unquiesce_dev(lo);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ffa1e7ada456087c2402b37cd6b2863ced29aff0

### Commit Message
```
[PATCH] block: Make request_queue lockdep splats show up earlier
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

In recent kernels, there are lockdep splats around the
struct request_queue::io_lockdep_map, similar to [1], but they
typically don't show up until reclaim with writeback happens.

Having multiple kernel versions released with a known risc of kernel
deadlock during reclaim writeback should IMHO be addressed and
backported to -stable with the highest priority.

In order to have these lockdep splats show up earlier,
preferrably during system initialization, prime the
struct request_queue::io_lockdep_map as GFP_KERNEL reclaim-
tainted. This will instead lead to lockdep splats looking similar
to [2], but without the need for reclaim + writeback
happening.

[1]:
[  189.762244] ======================================================
[  189.762432] WARNING: possible circular locking dependency detected
[  189.762441] 6.14.0-rc6-xe+ #6 Tainted: G     U
[  189.762450] ------------------------------------------------------
[  189.762459] kswapd0/119 is trying to acquire lock:
[  189.762467] ffff888110ceb710 (&q->q_usage_counter(io)#26){++++}-{0:0}, at: __submit_bio+0x76/0x230
[  189.762485]
               but task is already holding lock:
[  189.762494] ffffffff834c97c0 (fs_reclaim){+.+.}-{0:0}, at: balance_pgdat+0xbe/0xb00
[  189.762507]
               which lock already depends on the new lock.

[  189.762519]
               the existing dependency chain (in reverse order) is:
[  189.762529]
               -> #2 (fs_reclaim){+.+.}-{0:0}:
[  189.762540]        fs_reclaim_acquire+0xc5/0x100
[  189.762548]        kmem_cache_alloc_lru_noprof+0x4a/0x480
[  189.762558]        alloc_inode+0xaa/0xe0
[  189.762566]        iget_locked+0x157/0x330
[  189.762573]        kernfs_get_inode+0x1b/0x110
[  189.762582]        kernfs_get_tree+0x1b0/0x2e0
[  189.762590]        sysfs_get_tree+0x1f/0x60
[  189.762597]        vfs_get_tree+0x2a/0
```

### File: `block/blk-core.c`

**Changed lines:**
```diff
+	/* Teach lockdep about lock ordering (reclaim WRT queue freeze lock). */
+	fs_reclaim_acquire(GFP_KERNEL);
+	rwsem_acquire_read(&q->io_lockdep_map, 0, 0, _RET_IP_);
+	rwsem_release(&q->io_lockdep_map, _RET_IP_);
+	fs_reclaim_release(GFP_KERNEL);
+
```
