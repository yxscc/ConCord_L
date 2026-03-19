# Patch Context: SYZBOT-dcb8b3587445007f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4c62bd9cea7bcf10292f7e4c57a2bca332942697

### Commit Message
```
[PATCH] gfs2: Don't leave s_fs_info pointing to freed memory in
 init_sbd

When alloc_percpu() fails, sdp gets freed but sb->s_fs_info still points
to the same address. Move the assignment after that error check so that
s_fs_info can only point to a valid sdp or NULL, which is checked for
later in the error path, in gfs2_kill_super().

Reported-by: syzbot+dcb8b3587445007f5808@syzkaller.appspotmail.com
Signed-off-by: Andrew Price <anprice@redhat.com>
Signed-off-by: Bob Peterson <rpeterso@redhat.com>
---
 fs/gfs2/ops_fstype.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/gfs2/ops_fstype.c`

**Changed lines:**
```diff
-	sb->s_fs_info = sdp;
+	sb->s_fs_info = sdp;
```
