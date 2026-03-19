# Patch Context: SYZBOT-be93025dd45dccd8

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cd26d1c4d1bc947b56ae404998ae2276df7b39b7

### Commit Message
```
[PATCH] media: vb2: vb2_mmap: move lock up

If a filehandle is dup()ped, then it is possible to close it from one fd
and call mmap from the other. This creates a race condition in vb2_mmap
where it is using queue data that __vb2_queue_free (called from close())
is in the process of releasing.

By moving up the mutex_lock(mmap_lock) in vb2_mmap this race is avoided
since __vb2_queue_free is called with the same mutex locked. So vb2_mmap
now reads consistent buffer data.

Signed-off-by: Hans Verkuil <hverkuil@xs4all.nl>
Reported-by: syzbot+be93025dd45dccd8923c@syzkaller.appspotmail.com
Signed-off-by: Hans Verkuil <hansverk@cisco.com>
Signed-off-by: Mauro Carvalho Chehab <mchehab+samsung@kernel.org>
---
 drivers/media/common/videobuf2/videobuf2-core.c | 11 ++++++++---
 1 file changed, 8 insertions(+), 3 deletions(-)
```

### File: `drivers/media/common/videobuf2/videobuf2-core.c`

**Changed lines:**
```diff
+
+	mutex_lock(&q->mmap_lock);
+
-		return -EBUSY;
+		ret = -EBUSY;
+		goto unlock;
-		return ret;
+		goto unlock;
-	mutex_lock(&q->mmap_lock);
+
+unlock:
```
