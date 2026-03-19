# Patch Context: SYZBOT-eb441775f4f948a0

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b994ace83a2bc7699420f6a4c6b860c8da133159

### Commit Message
```
[PATCH] io_uring/waitid: fix KCSAN warning on io_waitid->head

Storing of the iw->head entry inside the wait_queue callback, or when
removing a waitid item, really should use proper load/store
acquire/release semantics, and KCSAN correctly warns of that. Ensure
that they do so.

Reported-by: syzbot+eb441775f4f948a0902f@syzkaller.appspotmail.com
Fixes: a48c0cbf28c0 ("io_uring/waitid: have io_waitid_complete() remove wait queue entry")
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 io_uring/waitid.c | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

### File: `io_uring/waitid.c`

**Changed lines:**
```diff
-	head = READ_ONCE(iw->head);
+	head = smp_load_acquire(&iw->head);
-		iw->head = NULL;
+		smp_store_release(&iw->head, NULL);
-	iw->head = NULL;
+	smp_store_release(&iw->head, NULL);
```
