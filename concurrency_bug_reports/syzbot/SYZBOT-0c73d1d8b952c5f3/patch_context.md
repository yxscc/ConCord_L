# Patch Context: SYZBOT-0c73d1d8b952c5f3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=70e42feab2e20618ddd0cbfc4ab4b08628236ecd

### Commit Message
```
[PATCH] ext4: fix possible double unlock when moving a directory

Fixes: 0813299c586b ("ext4: Fix possible corruption when moving a directory")
Link: https://lore.kernel.org/r/5efbe1b9-ad8b-4a4f-b422-24824d2b775c@kili.mountain
Reported-by: Dan Carpenter <error27@gmail.com>
Reported-by: syzbot+0c73d1d8b952c5f3d714@syzkaller.appspotmail.com
Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/ext4/namei.c | 4 +---
 1 file changed, 1 insertion(+), 3 deletions(-)
```

### File: `fs/ext4/namei.c`

**Changed lines:**
```diff
-		if (retval) {
-			inode_unlock(old.inode);
+		if (retval)
-		}
```
