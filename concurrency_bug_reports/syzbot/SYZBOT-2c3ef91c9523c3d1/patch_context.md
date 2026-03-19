# Patch Context: SYZBOT-2c3ef91c9523c3d1

## Section 1
- **Source**: https://github.com/alanskind/bcachefs/commit/d27565abe66ba5114800da39b4a4922722bd3531

### Commit Message
```
[PATCH] bcachefs: Fix possible console lock involved deadlock

Link: https://lore.kernel.org/all/6822ab02.050a0220.f2294.00cb.GAE@google.com/T/
Reported-by: syzbot+2c3ef91c9523c3d1a25c@syzkaller.appspotmail.com
Signed-off-by: Alan Huang <mmpgouride@gmail.com>
---
 fs/bcachefs/bcachefs.h      |  1 -
 fs/bcachefs/btree_locking.c |  2 +-
 fs/bcachefs/error.c         |  2 +-
 fs/bcachefs/super.c         | 11 +++--------
 fs/bcachefs/util.c          | 10 ++--------
 fs/bcachefs/util.h          |  2 +-
 6 files changed, 8 insertions(+), 20 deletions(-)
```

### File: `fs/bcachefs/bcachefs.h`

**Changed lines:**
```diff
-void bch2_print_str_nonblocking(struct bch_fs *, const char *, const char *);
```

### File: `fs/bcachefs/btree_locking.c`

**Changed lines:**
```diff
-		bch2_print_str_nonblocking(g->g->trans->c, KERN_ERR, buf.buf);
+		bch2_print_str(g->g->trans->c, KERN_ERR, buf.buf);
```

### File: `fs/bcachefs/error.c`

**Changed lines:**
```diff
-	bch2_print_str_nonblocking(c, KERN_ERR, buf.buf);
+	bch2_print_str(c, KERN_ERR, buf.buf);
```

### File: `fs/bcachefs/super.c`

**Changed lines:**
```diff
-			     const char *str, bool nonblocking)
+			     const char *str)
-	bch2_print_string_as_lines(KERN_ERR, str, nonblocking);
+	bch2_print_string_as_lines(KERN_ERR, str);
-	__bch2_print_str(c, prefix, str, false);
-}
-
-void bch2_print_str_nonblocking(struct bch_fs *c, const char *prefix, const char *str)
-{
-	__bch2_print_str(c, prefix, str, true);
+	__bch2_print_str(c, prefix, str);
```

### File: `fs/bcachefs/util.c`

**Changed lines:**
```diff
-void bch2_print_string_as_lines(const char *prefix, const char *lines,
-				bool nonblocking)
+void bch2_print_string_as_lines(const char *prefix, const char *lines)
-	if (!nonblocking) {
-		console_lock();
-		locked = true;
-	} else {
-		locked = console_trylock();
-	}
+	locked = console_trylock();
```

### File: `fs/bcachefs/util.h`

**Changed lines:**
```diff
-void bch2_print_string_as_lines(const char *, const char *, bool);
+void bch2_print_string_as_lines(const char *, const char *);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0acb385ec19c99b213d28a309a941790758c53a8

### Commit Message
```
[PATCH] bcachefs: Fix possible console lock involved deadlock

Link: https://lore.kernel.org/all/6822ab02.050a0220.f2294.00cb.GAE@google.com/T/
Reported-by: syzbot+2c3ef91c9523c3d1a25c@syzkaller.appspotmail.com
Signed-off-by: Alan Huang <mmpgouride@gmail.com>
Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/bcachefs.h      |  1 -
 fs/bcachefs/btree_locking.c |  2 +-
 fs/bcachefs/error.c         |  2 +-
 fs/bcachefs/super.c         | 11 +++--------
 fs/bcachefs/util.c          | 10 ++--------
 fs/bcachefs/util.h          |  2 +-
 6 files changed, 8 insertions(+), 20 deletions(-)
```

### File: `fs/bcachefs/bcachefs.h`

**Changed lines:**
```diff
-void bch2_print_str_nonblocking(struct bch_fs *, const char *, const char *);
```

### File: `fs/bcachefs/btree_locking.c`

**Changed lines:**
```diff
-	bch2_print_str_nonblocking(g->g->trans->c, KERN_ERR, buf.buf);
+	bch2_print_str(g->g->trans->c, KERN_ERR, buf.buf);
```

### File: `fs/bcachefs/error.c`

**Changed lines:**
```diff
-	bch2_print_str_nonblocking(c, KERN_ERR, buf.buf);
+	bch2_print_str(c, KERN_ERR, buf.buf);
```

### File: `fs/bcachefs/super.c`

**Changed lines:**
```diff
-			     const char *str, bool nonblocking)
+			     const char *str)
-	bch2_print_string_as_lines(KERN_ERR, str, nonblocking);
+	bch2_print_string_as_lines(KERN_ERR, str);
-	__bch2_print_str(c, prefix, str, false);
-}
-
-void bch2_print_str_nonblocking(struct bch_fs *c, const char *prefix, const char *str)
-{
-	__bch2_print_str(c, prefix, str, true);
+	__bch2_print_str(c, prefix, str);
```

### File: `fs/bcachefs/util.c`

**Changed lines:**
```diff
-void bch2_print_string_as_lines(const char *prefix, const char *lines,
-				bool nonblocking)
+void bch2_print_string_as_lines(const char *prefix, const char *lines)
-	if (!nonblocking) {
-		console_lock();
-		locked = true;
-	} else {
-		locked = console_trylock();
-	}
+	locked = console_trylock();
```

### File: `fs/bcachefs/util.h`

**Changed lines:**
```diff
-void bch2_print_string_as_lines(const char *, const char *, bool);
+void bch2_print_string_as_lines(const char *, const char *);
```
