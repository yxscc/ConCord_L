# Patch Context: SYZBOT-e149f7d1328c26f9

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b1bdcb59b64f806ef08d25a85c39ffb3ad841ce6

### Commit Message
```
[PATCH] xfrm: don't call xfrm_policy_cache_flush while holding
 spinlock

xfrm_policy_cache_flush can sleep, so it cannot be called while holding
a spinlock.  We could release the lock first, but I don't see why we need
to invoke this function here in first place, the packet path won't reuse
an xdst entry unless its still valid.

While at it, add an annotation to xfrm_policy_cache_flush, it would
have probably caught this bug sooner.

Fixes: ec30d78c14a813 ("xfrm: add xdst pcpu cache")
Reported-by: syzbot+e149f7d1328c26f9c12f@syzkaller.appspotmail.com
Signed-off-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Steffen Klassert <steffen.klassert@secunet.com>
---
 net/xfrm/xfrm_policy.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `net/xfrm/xfrm_policy.c`

**Changed lines:**
```diff
-	else
-		xfrm_policy_cache_flush();
+	might_sleep();
+
```
