# Patch Context: SYZBOT-36b06f219f2439fe

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f998b6b10144cd9809da6af02758615f789e8aa1

### Commit Message
```
[PATCH] netfilter: ipset: Missing nfnl_lock()/nfnl_unlock() is added
 to ip_set_net_exit()

Patch "netfilter: ipset: use nfnl_mutex_is_locked" is added the real
mutex locking check, which revealed the missing locking in ip_set_net_exit().

Signed-off-by: Jozsef Kadlecsik <kadlec@blackhole.kfki.hu>
Reported-by: syzbot+36b06f219f2439fe62e1@syzkaller.appspotmail.com
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
---
 net/netfilter/ipset/ip_set_core.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/netfilter/ipset/ip_set_core.c`

**Changed lines:**
```diff
+	nfnl_lock(NFNL_SUBSYS_IPSET);
+	nfnl_unlock(NFNL_SUBSYS_IPSET);
```
