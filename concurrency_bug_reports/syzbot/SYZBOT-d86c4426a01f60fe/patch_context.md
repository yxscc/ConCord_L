# Patch Context: SYZBOT-d86c4426a01f60fe

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=76e43c8ccaa35c30d5df853013561145a0f750a5

### Commit Message
```
[PATCH] fuse: fix deadlock with aio poll and fuse_iqueue::waitq.lock

When IOCB_CMD_POLL is used on the FUSE device, aio_poll() disables IRQs
and takes kioctx::ctx_lock, then fuse_iqueue::waitq.lock.

This may have to wait for fuse_iqueue::waitq.lock to be released by one
of many places that take it with IRQs enabled.  Since the IRQ handler
may take kioctx::ctx_lock, lockdep reports that a deadlock is possible.

Fix it by protecting the state of struct fuse_iqueue with a separate
spinlock, and only accessing fuse_iqueue::waitq using the versions of
the waitqueue functions which do IRQ-safe locking internally.

Reproducer:

	#include <fcntl.h>
	#include <stdio.h>
	#include <sys/mount.h>
	#include <sys/stat.h>
	#include <sys/syscall.h>
	#include <unistd.h>
	#include <linux/aio_abi.h>

	int main()
	{
		char opts[128];
		int fd = open("/dev/fuse", O_RDWR);
		aio_context_t ctx = 0;
		struct iocb cb = { .aio_lio_opcode = IOCB_CMD_POLL, .aio_fildes = fd };
		struct iocb *cbp = &cb;

		sprintf(opts, "fd=%d,rootmode=040000,user_id=0,group_id=0", fd);
		mkdir("mnt", 0700);
		mount("foo",  "mnt", "fuse", 0, opts);
		syscall(__NR_io_setup, 1, &ctx);
		syscall(__NR_io_submit, ctx, 1, &cbp);
	}

Beginning of lockdep output:

	=====================================================
	WARNING: SOFTIRQ-safe -> SOFTIRQ-unsafe lock order detected
	5.3.0-rc5 #9 Not tainted
	-----------------------------------------------------
	syz_fuse/135 [HC0[0]:SC0[0]:HE0:SE1] is trying to acquire:
	000000003590ceda (&fiq->waitq){+.+.}, at: spin_lock include/linux/spinlock.h:338 [inline]
	000000003590ceda (&fiq->waitq){+.+.}, at: aio_poll fs/aio.c:1751 [inline]
	000000003590ceda (&fiq->waitq){+.+.}, at: __io_submit_one.constprop.0+0x203/0x5b0 fs/aio.c:1825

	and this task is already holding:
	0000000075037284 (&(&ctx->ctx_lock)->rlock){..-.}, at: spin_lock_irq include/linux/spinlock.h:363 [inline]
	0000000075037284 (&(&ctx->ctx_lock)->rlock){..-.}, at: aio_poll fs/aio.c:1749 [inline]
	0000000075037284
```

### File: `fs/fuse/dev.c`

**Changed lines:**
```diff
-	wake_up_locked(&fiq->waitq);
+	wake_up(&fiq->waitq);
-	spin_lock(&fiq->waitq.lock);
+	spin_lock(&fiq->lock);
-		wake_up_locked(&fiq->waitq);
+		wake_up(&fiq->waitq);
-	spin_unlock(&fiq->waitq.lock);
+	spin_unlock(&fiq->lock);
-		spin_lock(&fiq->waitq.lock);
+		spin_lock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-		spin_lock(&fiq->waitq.lock);
+		spin_lock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-	spin_lock(&fiq->waitq.lock);
+	spin_lock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-			spin_unlock(&fiq->waitq.lock);
+			spin_unlock(&fiq->lock);
-		wake_up_locked(&fiq->waitq);
+		wake_up(&fiq->waitq);
-	spin_unlock(&fiq->waitq.lock);
+	spin_unlock(&fiq->lock);
-		spin_lock(&fiq->waitq.lock);
+		spin_lock(&fiq->lock);
-			spin_unlock(&fiq->waitq.lock);
+			spin_unlock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-	spin_lock(&fiq->waitq.lock);
+	spin_lock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-		spin_unlock(&fiq->waitq.lock);
+		spin_unlock(&fiq->lock);
-	spin_lock(&fiq->waitq.lock);
+	spin_lock(&fiq->lock);
-	spin_unlock(&fiq->waitq.lock);
+	spin_unlock(&fiq->lock);
- * Called with fiq->waitq.lock held, releases it
+ * Called with fiq->lock held, releases it
-__releases(fiq->waitq.lock)
+__releases(fiq->lock)
-	spin_unlock(&fiq->waitq.lock);
+	spin_unlock(&fiq->lock);
-__releases(fiq->waitq.lock)
+__releases(fiq->lock)
... (truncated)
```

### File: `fs/fuse/fuse_i.h`

**Changed lines:**
```diff
+	/** Lock protecting accesses to members of this structure */
+	spinlock_t lock;
+
```

### File: `fs/fuse/inode.c`

**Changed lines:**
```diff
+	spin_lock_init(&fiq->lock);
```
