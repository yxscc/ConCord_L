# Patch Context: SYZBOT-8ab6f1042021b4ee

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8aaff15168cfbc7c8980fdb0e8a585f1afe56ec0

### Commit Message
```
[PATCH] ceph: avoid a use-after-free in ceph_destroy_options()

syzbot reported a use-after-free in ceph_destroy_options(), called from
ceph_mount().  The problem was that create_fs_client() consumed the opt
pointer on some errors, but not on all of them.  Make sure it always
consumes both libceph and ceph options.

Reported-by: syzbot+8ab6f1042021b4eed062@syzkaller.appspotmail.com
Signed-off-by: Ilya Dryomov <idryomov@gmail.com>
Reviewed-by: "Yan, Zheng" <zyan@redhat.com>
---
 fs/ceph/super.c | 16 +++++++++++-----
 1 file changed, 11 insertions(+), 5 deletions(-)
```

### File: `fs/ceph/super.c`

**Changed lines:**
```diff
+ *
+ * Success or not, this function consumes @fsopt and @opt.
-	int err = -ENOMEM;
+	int err;
-	if (!fsc)
-		return ERR_PTR(-ENOMEM);
+	if (!fsc) {
+		err = -ENOMEM;
+		goto fail;
+	}
+	opt = NULL; /* fsc->client now owns this */
+	if (opt)
+		ceph_destroy_options(opt);
+	destroy_mount_options(fsopt);
-		destroy_mount_options(fsopt);
-		ceph_destroy_options(opt);
```
