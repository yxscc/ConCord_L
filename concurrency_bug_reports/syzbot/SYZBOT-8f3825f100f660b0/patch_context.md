# Patch Context: SYZBOT-8f3825f100f660b0

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f4d93013d06d30718c19708c8477bab9670fd889

### Commit Message
```
[PATCH] bcachefs: error_throw counter

Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/bcachefs.h           | 17 +++++++++--------
 fs/bcachefs/sb-counters_format.h |  3 ++-
 2 files changed, 11 insertions(+), 9 deletions(-)
```

### File: `fs/bcachefs/bcachefs.h`

**Changed lines:**
```diff
-static inline int __bch2_err_trace(struct bch_fs *c, int err)
-{
-	trace_error_throw(c, err, _THIS_IP_);
-	return err;
-}
-
-#define bch_err_throw(_c, _err) __bch2_err_trace(_c, -BCH_ERR_##_err)
-
+static inline int __bch2_err_trace(struct bch_fs *c, int err)
+{
+	this_cpu_inc(c->counters[BCH_COUNTER_error_throw]);
+	trace_error_throw(c, err, _THIS_IP_);
+	return err;
+}
+
+#define bch_err_throw(_c, _err) __bch2_err_trace(_c, -BCH_ERR_##_err)
+
```

### File: `fs/bcachefs/sb-counters_format.h`

**Changed lines:**
```diff
-	x(write_buffer_flush_sync,			78,	TYPE_COUNTER)
+	x(write_buffer_flush_sync,			78,	TYPE_COUNTER)	\
+	x(error_throw,					93,	TYPE_COUNTER)
```
