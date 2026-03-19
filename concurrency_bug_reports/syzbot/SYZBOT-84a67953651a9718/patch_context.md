# Patch Context: SYZBOT-84a67953651a9718

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8241f7f983b972823431d762f7c3c9fe0f2a7b00

### Commit Message
```
[PATCH] xfs: don't iunlock the quota ip when quota block

In xfs_qm_dqalloc, we join the locked quota inode to the transaction we
use to allocate blocks.  If the allocation or mapping fails, we're not
allowed to unlock the inode because the transaction code is in charge of
unlocking it for us.  Therefore, remove the iunlock call to avoid
blowing asserts about unbalanced locking + mount hang.

Found by corrupting the AGF and allocating space in the filesystem
(quotacheck) immediately after mount.  The upcoming agfl wrapping fixup
test will trigger this scenario.

Signed-off-by: Darrick J. Wong <darrick.wong@oracle.com>
Reviewed-by: Brian Foster <bfoster@redhat.com>
---
 fs/xfs/xfs_dquot.c | 2 --
 1 file changed, 2 deletions(-)
```

### File: `fs/xfs/xfs_dquot.c`

**Changed lines:**
```diff
-	xfs_iunlock(quotip, XFS_ILOCK_EXCL);
-
```
