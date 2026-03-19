# Patch Context: SYZBOT-b57f46d8d6ea5196

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a7caa88f8b72c136f9a401f498471b8a8e35370d

### Commit Message
```
[PATCH] ceph: fix use-after-free for fsc->mdsc

If the ceph_mdsc_init() fails, it will free the mdsc already.

Reported-by: syzbot+b57f46d8d6ea51960b8c@syzkaller.appspotmail.com
Signed-off-by: Xiubo Li <xiubli@redhat.com>
Reviewed-by: Jeff Layton <jlayton@kernel.org>
Signed-off-by: Ilya Dryomov <idryomov@gmail.com>
---
 fs/ceph/mds_client.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `fs/ceph/mds_client.c`

**Changed lines:**
```diff
-	fsc->mdsc = mdsc;
+
+	fsc->mdsc = mdsc;
```
