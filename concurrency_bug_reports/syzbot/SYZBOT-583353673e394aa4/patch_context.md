# Patch Context: SYZBOT-583353673e394aa4

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2967acbb257a6a9bf912f4778b727e00972eac9b

### Commit Message
```
[PATCH] blktrace: fix trace mutex deadlock

A previous commit changed the locking around registration/cleanup,
but direct callers of blk_trace_remove() were missed. This means
that if we hit the error path in setup, we will deadlock on
attempting to re-acquire the queue trace mutex.

Fixes: 1f2cac107c59 ("blktrace: fix unlocked access to init/start-stop/teardown")
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 kernel/trace/blktrace.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `kernel/trace/blktrace.c`

**Changed lines:**
```diff
-		blk_trace_remove(q);
+		__blk_trace_remove(q);
-		blk_trace_remove(q);
+		__blk_trace_remove(q);
```
