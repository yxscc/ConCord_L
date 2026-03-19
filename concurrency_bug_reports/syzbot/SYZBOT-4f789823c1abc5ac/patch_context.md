# Patch Context: SYZBOT-4f789823c1abc5ac

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=850fd2abbe02eb2b52cbb1550adbcc89b36d65de

### Commit Message
```
[PATCH] block: cleanup q->srcu

srcu structure has to be cleanup via cleanup_srcu_struct(), so fix it.

Reported-by: syzbot+4f789823c1abc5accf13@syzkaller.appspotmail.com
Fixes: 704b914f15fb ("blk-mq: move srcu from blk_mq_hw_ctx to request_queue")
Signed-off-by: Ming Lei <ming.lei@redhat.com>
Reviewed-by: Christoph Hellwig <hch@lst.de>
Link: https://lore.kernel.org/r/20220111123401.520192-1-ming.lei@redhat.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 block/blk-sysfs.c | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `block/blk-sysfs.c`

**Changed lines:**
```diff
+	if (blk_queue_has_srcu(q))
+		cleanup_srcu_struct(q->srcu);
+
```
