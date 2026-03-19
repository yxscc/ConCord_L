# Patch Context: SYZBOT-e088be3c2d5c05aa

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ff1dd05f82338cc0be15285035b55b517b4c64a2

### Commit Message
```
[PATCH] bcachefs: bch2_trans_relock() is trylock for lockdep

fix some spurious lockdep splats

Reported-by: syzbot+e088be3c2d5c05aaac35@syzkaller.appspotmail.com
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/btree_iter.c    | 8 ++++----
 fs/bcachefs/btree_locking.c | 2 +-
 fs/bcachefs/btree_locking.h | 4 ++--
 3 files changed, 7 insertions(+), 7 deletions(-)
```

### File: `fs/bcachefs/btree_iter.c`

**Changed lines:**
```diff
-	trans_set_locked(trans);
+	trans_set_locked(trans, false);
-	trans_set_locked(trans);
+	trans_set_locked(trans, false);
-	trans_set_locked(trans);
+	trans_set_locked(trans, false);
-	trans_set_locked(trans);
+	trans_set_locked(trans, false);
```

### File: `fs/bcachefs/btree_locking.c`

**Changed lines:**
```diff
-	trans_set_locked(trans);
+	trans_set_locked(trans, true);
```

### File: `fs/bcachefs/btree_locking.h`

**Changed lines:**
```diff
-static inline void trans_set_locked(struct btree_trans *trans)
+static inline void trans_set_locked(struct btree_trans *trans, bool try)
-		lock_acquire_exclusive(&trans->dep_map, 0, 0, NULL, _THIS_IP_);
+		lock_acquire_exclusive(&trans->dep_map, 0, try, NULL, _THIS_IP_);
```
