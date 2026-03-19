# Patch Context: SYZBOT-9e0404b505e604f6

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0b50b7313ef2494926df30ce8e2ce284f1b847fc

### Commit Message
```
[PATCH] bcachefs: Fix refcounting in discard path

bch_dev->io_ref does not protect against the filesystem going away;
bch_fs->writes does.

Thus the filesystem write ref needs to be the last ref we release.

Reported-by: syzbot+9e0404b505e604f67e41@syzkaller.appspotmail.com
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/alloc_background.c | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
```

### File: `fs/bcachefs/alloc_background.c`

**Changed lines:**
```diff
-	bch2_write_ref_put(c, BCH_WRITE_REF_discard);
+	bch2_write_ref_put(c, BCH_WRITE_REF_discard);
-	if (!bch2_dev_get_ioref(c, ca->dev_idx, WRITE))
+	if (!bch2_write_ref_tryget(c, BCH_WRITE_REF_discard))
-	if (!bch2_write_ref_tryget(c, BCH_WRITE_REF_discard))
-		goto put_ioref;
+	if (!bch2_dev_get_ioref(c, ca->dev_idx, WRITE))
+		goto put_write_ref;
-	bch2_write_ref_put(c, BCH_WRITE_REF_discard);
-put_ioref:
+put_write_ref:
+	bch2_write_ref_put(c, BCH_WRITE_REF_discard);
```
