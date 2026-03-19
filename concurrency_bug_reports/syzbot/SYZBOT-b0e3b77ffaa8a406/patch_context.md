# Patch Context: SYZBOT-b0e3b77ffaa8a406

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5623eb1ed035f01dfa620366a82b667545b10c82

### Commit Message
```
[PATCH] io_uring/tctx: add separate lock for list of tctx's in ctx

ctx->tcxt_list holds the tasks using this ring, and it's currently
protected by the normal ctx->uring_lock. However, this can cause a
circular locking issue, as reported by syzbot, where cancelations off
exec end up needing to remove an entry from this list:

======================================================
WARNING: possible circular locking dependency detected
syzkaller #0 Tainted: G             L
------------------------------------------------------
syz.0.9999/12287 is trying to acquire lock:
ffff88805851c0a8 (&ctx->uring_lock){+.+.}-{4:4}, at: io_uring_del_tctx_node+0xf0/0x2c0 io_uring/tctx.c:179

but task is already holding lock:
ffff88802db5a2e0 (&sig->cred_guard_mutex){+.+.}-{4:4}, at: prepare_bprm_creds fs/exec.c:1360 [inline]
ffff88802db5a2e0 (&sig->cred_guard_mutex){+.+.}-{4:4}, at: bprm_execve+0xb9/0x1400 fs/exec.c:1733

which lock already depends on the new lock.

the existing dependency chain (in reverse order) is:

-> #2 (&sig->cred_guard_mutex){+.+.}-{4:4}:
       __mutex_lock_common kernel/locking/mutex.c:614 [inline]
       __mutex_lock+0x187/0x1350 kernel/locking/mutex.c:776
       proc_pid_attr_write+0x547/0x630 fs/proc/base.c:2837
       vfs_write+0x27e/0xb30 fs/read_write.c:684
       ksys_write+0x145/0x250 fs/read_write.c:738
       do_syscall_x64 arch/x86/entry/syscall_64.c:63 [inline]
       do_syscall_64+0xec/0xf80 arch/x86/entry/syscall_64.c:94
       entry_SYSCALL_64_after_hwframe+0x77/0x7f

-> #1 (sb_writers#3){.+.+}-{0:0}:
       percpu_down_read_internal include/linux/percpu-rwsem.h:53 [inline]
       percpu_down_read_freezable include/linux/percpu-rwsem.h:83 [inline]
       __sb_start_write include/linux/fs/super.h:19 [inline]
       sb_start_write+0x4d/0x1c0 include/linux/fs/super.h:125
       mnt_want_write+0x41/0x90 fs/namespace.c:499
       open_last_lookups fs/namei.c:4529 [inline]
       path_openat+0xadd/0x3dd0 fs/namei.c:4784
       do_filp_open+0x1fa/0x4
```

### File: `include/linux/io_uring_types.h`

**Changed lines:**
```diff
+	/*
+	 * List of tctx nodes for this ctx, protected by tctx_lock. For
+	 * cancelation purposes, nests under uring_lock.
+	 */
+	struct list_head		tctx_list;
+	struct mutex			tctx_lock;
+
-	struct list_head		tctx_list;
```

### File: `io_uring/cancel.c`

**Changed lines:**
```diff
+	__set_current_state(TASK_RUNNING);
+	mutex_lock(&ctx->tctx_lock);
+	mutex_unlock(&ctx->tctx_lock);
+	mutex_lock(&ctx->tctx_lock);
+	mutex_unlock(&ctx->tctx_lock);
```

### File: `io_uring/io_uring.c`

**Changed lines:**
```diff
+	mutex_init(&ctx->tctx_lock);
+	mutex_lock(&ctx->tctx_lock);
+		mutex_unlock(&ctx->tctx_lock);
+		mutex_lock(&ctx->tctx_lock);
+	mutex_unlock(&ctx->tctx_lock);
```

### File: `io_uring/register.c`

**Changed lines:**
```diff
+	mutex_lock(&ctx->tctx_lock);
+	mutex_unlock(&ctx->tctx_lock);
```

### File: `io_uring/tctx.c`

**Changed lines:**
```diff
-		mutex_lock(&ctx->uring_lock);
+		mutex_lock(&ctx->tctx_lock);
-		mutex_unlock(&ctx->uring_lock);
+		mutex_unlock(&ctx->tctx_lock);
-	mutex_lock(&node->ctx->uring_lock);
+	mutex_lock(&node->ctx->tctx_lock);
-	mutex_unlock(&node->ctx->uring_lock);
+	mutex_unlock(&node->ctx->tctx_lock);
```
