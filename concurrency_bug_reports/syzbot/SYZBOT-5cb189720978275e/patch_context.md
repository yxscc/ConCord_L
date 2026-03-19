# Patch Context: SYZBOT-5cb189720978275e

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7dc68e98757a8eccf8ca7a53a29b896f1eef1f76

### Commit Message
```
[PATCH] netfilter: xt_RATEEST: acquire xt_rateest_mutex for hash
 insert

rateest_hash is supposed to be protected by xt_rateest_mutex,
and, as suggested by Eric, lookup and insert should be atomic,
so we should acquire the xt_rateest_mutex once for both.

So introduce a non-locking helper for internal use and keep the
locking one for external.

Reported-by: <syzbot+5cb189720978275e4c75@syzkaller.appspotmail.com>
Fixes: 5859034d7eb8 ("[NETFILTER]: x_tables: add RATEEST target")
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Reviewed-by: Florian Westphal <fw@strlen.de>
Reviewed-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/xt_RATEEST.c | 22 +++++++++++++++++-----
 1 file changed, 17 insertions(+), 5 deletions(-)
```

### File: `net/netfilter/xt_RATEEST.c`

**Changed lines:**
```diff
-struct xt_rateest *xt_rateest_lookup(const char *name)
+static struct xt_rateest *__xt_rateest_lookup(const char *name)
-	mutex_lock(&xt_rateest_mutex);
-			mutex_unlock(&xt_rateest_mutex);
-	mutex_unlock(&xt_rateest_mutex);
+
+
+struct xt_rateest *xt_rateest_lookup(const char *name)
+{
+	struct xt_rateest *est;
+
+	mutex_lock(&xt_rateest_mutex);
+	est = __xt_rateest_lookup(name);
+	mutex_unlock(&xt_rateest_mutex);
+	return est;
+}
-	est = xt_rateest_lookup(info->name);
+	mutex_lock(&xt_rateest_mutex);
+	est = __xt_rateest_lookup(info->name);
+		mutex_unlock(&xt_rateest_mutex);
+	mutex_unlock(&xt_rateest_mutex);
+	mutex_unlock(&xt_rateest_mutex);
```
