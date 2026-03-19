# Patch Context: SYZBOT-9b260fc33297966f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6d816e088c359866f9867057e04f244c608c42fe

### Commit Message
```
[PATCH] io_uring: hold 'ctx' reference around task_work queue +
 execute

We're holding the request reference, but we need to go one higher
to ensure that the ctx remains valid after the request has finished.
If the ring is closed with pending task_work inflight, and the
given io_kiocb finishes sync during issue, then we need a reference
to the ring itself around the task_work execution cycle.

Cc: stable@vger.kernel.org # v5.7+
Reported-by: syzbot+9b260fc33297966f5a8e@syzkaller.appspotmail.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 fs/io_uring.c | 15 +++++++++++++++
 1 file changed, 15 insertions(+)
```

### File: `fs/io_uring.c`

**Changed lines:**
```diff
+	struct io_ring_ctx *ctx = req->ctx;
+	percpu_ref_put(&ctx->refs);
+	percpu_ref_get(&req->ctx->refs);
+
+	percpu_ref_put(&ctx->refs);
+	percpu_ref_get(&req->ctx->refs);
+
+	percpu_ref_get(&req->ctx->refs);
+
+	percpu_ref_get(&req->ctx->refs);
+
+	struct io_ring_ctx *ctx = req->ctx;
+	percpu_ref_put(&ctx->refs);
+		percpu_ref_put(&ctx->refs);
+	percpu_ref_put(&ctx->refs);
```
