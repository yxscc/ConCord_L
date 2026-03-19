# Patch Context: SYZBOT-0333a6f4b88bcd68

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8832fc1e502687869606bb0a7b79848ed3bf036f

### Commit Message
```
[PATCH] udf: Fix lock ordering in udf_evict_inode()

udf_evict_inode() calls udf_setsize() to truncate deleted inode.
However inode deletion through udf_evict_inode() can happen from inode
reclaim context and udf_setsize() grabs mapping->invalidate_lock which
isn't generally safe to acquire from fs reclaim context since we
allocate pages under mapping->invalidate_lock for example in a page
fault path.  This is however not a real deadlock possibility as by the
time udf_evict_inode() is called, nobody can be accessing the inode,
even less work with its page cache. So this is just a lockdep triggering
false positive. Fix the problem by moving mapping->invalidate_lock
locking outsize of udf_setsize() into udf_setattr() as grabbing
mapping->invalidate_lock from udf_evict_inode() is pointless.

Reported-by: syzbot+0333a6f4b88bcd68a62f@syzkaller.appspotmail.com
Fixes: b9a861fd527a ("udf: Protect truncate and file type conversion with invalidate_lock")
Signed-off-by: Jan Kara <jack@suse.cz>
---
 fs/udf/file.c  |  2 ++
 fs/udf/inode.c | 11 ++++-------
 2 files changed, 6 insertions(+), 7 deletions(-)
```

### File: `fs/udf/file.c`

**Changed lines:**
```diff
+		filemap_invalidate_lock(inode->i_mapping);
+		filemap_invalidate_unlock(inode->i_mapping);
```

### File: `fs/udf/inode.c`

**Changed lines:**
```diff
-	filemap_invalidate_lock(inode->i_mapping);
-				goto out_unlock;
+				return err;
-			goto out_unlock;
+			return err;
-			goto out_unlock;
+			return err;
-			goto out_unlock;
+			return err;
-out_unlock:
-	filemap_invalidate_unlock(inode->i_mapping);
```
