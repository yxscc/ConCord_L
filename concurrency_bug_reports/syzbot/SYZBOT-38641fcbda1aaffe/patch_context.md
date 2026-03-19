# Patch Context: SYZBOT-38641fcbda1aaffe

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=49f2d182638a54ecda9cb35ede5224f8d9f5f2e6

### Commit Message
```
[PATCH] bcachefs: Kill unnecessary mark_lock usage

We can't hold mark_lock while calling fsck_err() - that's a deadlock,
mark_lock is meant to be a leaf node lock.

It's also unnecessary for gc_bucket() and bucket_gen(); rcu suffices
since the bucket_gens array describes its size, and we can't race with
device removal or resize during gc/fsck since that takes state lock.

Reported-by: syzbot+38641fcbda1aaffefdd4@syzkaller.appspotmail.com
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/alloc_foreground.c |  4 ----
 fs/bcachefs/bcachefs.h         |  6 ++---
 fs/bcachefs/btree_gc.c         |  7 ------
 fs/bcachefs/buckets.c          | 40 ++++++++++------------------------
 fs/bcachefs/buckets.h          |  9 ++++----
 fs/bcachefs/ec.c               |  6 ++---
 fs/bcachefs/errcode.h          |  1 +
 fs/bcachefs/super.c            |  2 --
 8 files changed, 20 insertions(+), 55 deletions(-)
```

### File: `fs/bcachefs/alloc_foreground.c`

**Changed lines:**
```diff
-	percpu_down_read(&c->mark_lock);
-
-
-	percpu_up_read(&c->mark_lock);
```

### File: `fs/bcachefs/bcachefs.h`

**Changed lines:**
```diff
-	 * Per-bucket arrays are protected by c->mark_lock, bucket_lock and
-	 * gc_gens_lock, for device resize - holding any is sufficient for
-	 * access: Or rcu_read_lock(), but only for dev_ptr_stale():
+	 * Per-bucket arrays are protected by either rcu_read_lock or
+	 * state_lock, for device resize.
-	struct rw_semaphore	bucket_lock;
```

### File: `fs/bcachefs/btree_gc.c`

**Changed lines:**
```diff
-	percpu_down_read(&c->mark_lock);
-	percpu_up_read(&c->mark_lock);
-		percpu_down_read(&c->mark_lock);
-		percpu_up_read(&c->mark_lock);
-	percpu_down_read(&c->mark_lock);
-			percpu_up_read(&c->mark_lock);
-	percpu_up_read(&c->mark_lock);
```

### File: `fs/bcachefs/buckets.c`

**Changed lines:**
```diff
-	percpu_down_read(&c->mark_lock);
-
-		percpu_up_read(&c->mark_lock);
-		percpu_down_read(&c->mark_lock);
-
-	percpu_up_read(&c->mark_lock);
-		percpu_down_read(&c->mark_lock);
-			goto err_unlock;
+			goto err;
-err_unlock:
-		percpu_up_read(&c->mark_lock);
-	percpu_down_read(&c->mark_lock);
-		goto err_unlock;
+		goto err;
-		goto err;
+		goto err_unlock;
-		goto err;
+		goto err_unlock;
-	percpu_up_read(&c->mark_lock);
-err:
-	bucket_unlock(g);
-	percpu_up_read(&c->mark_lock);
+	bucket_unlock(g);
+err:
-	BUG_ON(resize && ca->buckets_nouse);
+	if (resize)
+		lockdep_assert_held(&c->state_lock);
+
+	if (resize && ca->buckets_nouse)
+		return -BCH_ERR_no_resize_with_buckets_nouse;
-	if (resize) {
-		down_write(&ca->bucket_lock);
-		percpu_down_write(&c->mark_lock);
-	}
-
-	if (resize) {
-		percpu_up_write(&c->mark_lock);
-		up_write(&ca->bucket_lock);
-	}
-
```

### File: `fs/bcachefs/buckets.h`

**Changed lines:**
```diff
-	return genradix_ptr(&ca->buckets_gc, b);
+	return bucket_valid(ca, b)
+		? genradix_ptr(&ca->buckets_gc, b)
+		: NULL;
-				     !ca->fs ||
-				     percpu_rwsem_is_held(&ca->fs->mark_lock) ||
-				     lockdep_is_held(&ca->fs->state_lock) ||
-				     lockdep_is_held(&ca->bucket_lock));
+				     lockdep_is_held(&ca->fs->state_lock));
```

### File: `fs/bcachefs/ec.c`

**Changed lines:**
```diff
-		percpu_down_read(&c->mark_lock);
-			goto err_unlock;
+			goto err;
-err_unlock:
-		percpu_up_read(&c->mark_lock);
+
```

### File: `fs/bcachefs/errcode.h`

**Changed lines:**
```diff
+	x(EINVAL,			no_resize_with_buckets_nouse)		\
```

### File: `fs/bcachefs/super.c`

**Changed lines:**
```diff
-	init_rwsem(&ca->bucket_lock);
-
```
