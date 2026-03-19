# Patch Context: SYZBOT-319d600149b51a64

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=de526f401284e1638d4c97cb5a4c292ac3f37655

### Commit Message
```
[PATCH] netfilter: xt_hashlimit: fix lock imbalance

syszkaller found that rcu was not held in hashlimit_mt_common()

We only need to enable BH at this point.

Fixes: bea74641e378 ("netfilter: xt_hashlimit: add rate match mode")
Signed-off-by: Eric Dumazet <edumazet@google.com>
Reported-by: syzkaller <syzkaller@googlegroups.com>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/xt_hashlimit.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `net/netfilter/xt_hashlimit.c`

**Changed lines:**
```diff
-			rcu_read_unlock_bh();
+			local_bh_enable();
```
