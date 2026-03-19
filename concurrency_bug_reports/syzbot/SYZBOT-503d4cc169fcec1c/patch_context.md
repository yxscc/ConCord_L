# Patch Context: SYZBOT-503d4cc169fcec1c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=84c4e1f89fefe70554da0ab33be72c9be7994379

### Commit Message
```
[PATCH] aio: simplify - and fix - fget/fput for io_submit()

Al Viro root-caused a race where the IOCB_CMD_POLL handling of
fget/fput() could cause us to access the file pointer after it had
already been freed:

 "In more details - normally IOCB_CMD_POLL handling looks so:

   1) io_submit(2) allocates aio_kiocb instance and passes it to
      aio_poll()

   2) aio_poll() resolves the descriptor to struct file by req->file =
      fget(iocb->aio_fildes)

   3) aio_poll() sets ->woken to false and raises ->ki_refcnt of that
      aio_kiocb to 2 (bumps by 1, that is).

   4) aio_poll() calls vfs_poll(). After sanity checks (basically,
      "poll_wait() had been called and only once") it locks the queue.
      That's what the extra reference to iocb had been for - we know we
      can safely access it.

   5) With queue locked, we check if ->woken has already been set to
      true (by aio_poll_wake()) and, if it had been, we unlock the
      queue, drop a reference to aio_kiocb and bugger off - at that
      point it's a responsibility to aio_poll_wake() and the stuff
      called/scheduled by it. That code will drop the reference to file
      in req->file, along with the other reference to our aio_kiocb.

   6) otherwise, we see whether we need to wait. If we do, we unlock the
      queue, drop one reference to aio_kiocb and go away - eventual
      wakeup (or cancel) will deal with the reference to file and with
      the other reference to aio_kiocb

   7) otherwise we remove ourselves from waitqueue (still under the
      queue lock), so that wakeup won't get us. No async activity will
      be happening, so we can safely drop req->file and iocb ourselves.

  If wakeup happens while we are in vfs_poll(), we are fine - aio_kiocb
  won't get freed under us, so we can do all the checks and locking
  safely. And we don't touch ->file if we detect that case.

  However, vfs_poll() most certainly *does* touch the file it had been
  given. So wakeup coming while we are
```

### File: `fs/aio.c`

**Changed lines:**
```diff
+/*
+ * First field must be the file pointer in all the
+ * iocb unions! See also 'struct kiocb' in <linux/fs.h>
+ */
-	struct work_struct	work;
+	struct work_struct	work;
+/*
+ * NOTE! Each of the iocb union members has the file pointer
+ * as the first entry in their struct definition. So you can
+ * access the file pointer through any of the sub-structs,
+ * or directly as just 'ki_filp' in this struct.
+ */
+		struct file		*ki_filp;
+		if (iocb->ki_filp)
+			fput(iocb->ki_filp);
-	fput(kiocb->ki_filp);
-	req->ki_filp = fget(iocb->aio_fildes);
-	if (unlikely(!req->ki_filp))
-		return -EBADF;
-			goto out_fput;
+			return ret;
-		goto out_fput;
+		return ret;
-
-out_fput:
-	fput(req->ki_filp);
-	return ret;
-
-	ret = -EBADF;
-		goto out_fput;
+		return -EBADF;
-		goto out_fput;
+		return -EINVAL;
-		goto out_fput;
+		return ret;
-out_fput:
-	if (unlikely(ret))
-		fput(file);
-	ret = -EBADF;
-		goto out_fput;
-	ret = -EINVAL;
+		return -EBADF;
-		goto out_fput;
+		return -EINVAL;
-		goto out_fput;
+		return ret;
-out_fput:
-	if (unlikely(ret))
-		fput(file);
-	fput(req->file);
... (truncated)
```

### File: `include/linux/fs.h`

**Changed lines:**
```diff
+
+	/* The 'ki_filp' pointer is shared in a union for aio */
+	randomized_struct_fields_start
+
-} __randomize_layout;
+
+	randomized_struct_fields_end
+};
```
