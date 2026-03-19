# Patch Context: SYZBOT-bea68382bae9490e

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e0ff126ee7ad405c1ef531f9f3db92929de4f20f

### Commit Message
```
[PATCH] pipe: Fix bogus dereference in iov_iter_alignment()

We cannot look at 'i->pipe' unless we know the iter is a pipe. Move the
ring_size load to a branch in iov_iter_alignment() where we've already
checked the iter is a pipe to avoid bogus dereference.

Reported-by: syzbot+bea68382bae9490e7dd6@syzkaller.appspotmail.com
Fixes: 8cefc107ca54 ("pipe: Use head and tail pointers for the ring, not cursor and length")
Signed-off-by: Jan Kara <jack@suse.cz>
Signed-off-by: Al Viro <viro@zeniv.linux.org.uk>
---
 lib/iov_iter.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `lib/iov_iter.c`

**Changed lines:**
```diff
-	unsigned int p_mask = i->pipe->ring_size - 1;
+		unsigned int p_mask = i->pipe->ring_size - 1;
+
```
