# Patch Context: SYZBOT-a3a9a61224ed3b7f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=03ef80b469d5d83530ce1ce15be78a40e5300f9b

### Commit Message
```
[PATCH] bcachefs: Ignore unknown mount options

This makes mount option handling consistent with other filesystems -
options may be handled at different layers, so an option we don't know
about might not be intended for us.

Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/opts.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `fs/bcachefs/opts.c`

**Changed lines:**
```diff
+		/* Unknown options are ignored: */
-			goto bad_opt;
+			continue;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8060bf1d83f7d404bacb0e5a38f2d4d8f4c9dfb7

### Commit Message
```
[PATCH] bcachefs: Fix snapshot_t() usage in
 bch2_fs_quota_read_inode()

bch2_fs_quota_read_inode() wasn't entirely updated to the
bch2_snapshot_tree() helper, which takes rcu lock.

Reported-by: syzbot+a3a9a61224ed3b7f0010@syzkaller.appspotmail.com
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/quota.c | 8 +++-----
 1 file changed, 3 insertions(+), 5 deletions(-)
```

### File: `fs/bcachefs/quota.c`

**Changed lines:**
```diff
-	int ret;
+	u32 tree = bch2_snapshot_tree(c, k.k->p.snapshot);
-	ret = bch2_snapshot_tree_lookup(trans,
-			bch2_snapshot_tree(c, k.k->p.snapshot), &s_t);
+	int ret = bch2_snapshot_tree_lookup(trans, tree, &s_t);
-			"%s: snapshot tree %u not found", __func__,
-			snapshot_t(c, k.k->p.snapshot)->tree);
+			"%s: snapshot tree %u not found", __func__, tree);
```
