# Patch Context: SYZBOT-6eaef7158b19e3fe

## Section 1
- **Source**: https://github.com/congwang/linux/commit/0e39a78dea11ab8cf4f71af50bde9d8419e28ea1

### Commit Message
```
[PATCH] fix

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/netrom/af_netrom.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `net/netrom/af_netrom.c`

**Changed lines:**
```diff
+	sock_hold(make);
-	sock_hold(make);
-	sock_put(make);
```

## Section 2
- **Source**: https://github.com/congwang/linux/commit/9bb25d06891a5089e7ebb93693625402349d7d0b

### Commit Message
```
[PATCH] netrom: hold sock refcnt before sk_receive_queue

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/netrom/af_netrom.c | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `net/netrom/af_netrom.c`

**Changed lines:**
```diff
+	sock_hold(make);
+
+	sock_put(make);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=c8c8218ec5af5d2598381883acbefbf604e56b5e

### Commit Message
```
[PATCH] netrom: fix a memory leak in nr_rx_frame()

When the skb is associated with a new sock, just assigning
it to skb->sk is not sufficient, we have to set its destructor
to free the sock properly too.

Reported-by: syzbot+d6636a36d3c34bd88938@syzkaller.appspotmail.com
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/netrom/af_netrom.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `net/netrom/af_netrom.c`

**Changed lines:**
```diff
-	skb->sk = NULL;		/* Initially we don't know who it's for */
+	skb_orphan(skb);
+	skb->destructor     = sock_efree;
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4638faac032756f7eab5524be7be56bee77e426b

### Commit Message
```
[PATCH] netrom: hold sock when setting skb->destructor

sock_efree() releases the sock refcnt, if we don't hold this refcnt
when setting skb->destructor to it, the refcnt would not be balanced.
This leads to several bug reports from syzbot.

I have checked other users of sock_efree(), all of them hold the
sock refcnt.

Fixes: c8c8218ec5af ("netrom: fix a memory leak in nr_rx_frame()")
Reported-and-tested-by: <syzbot+622bdabb128acc33427d@syzkaller.appspotmail.com>
Reported-and-tested-by: <syzbot+6eaef7158b19e3fec3a0@syzkaller.appspotmail.com>
Reported-and-tested-by: <syzbot+9399c158fcc09b21d0d2@syzkaller.appspotmail.com>
Reported-and-tested-by: <syzbot+a34e5f3d0300163f0c87@syzkaller.appspotmail.com>
Cc: Ralf Baechle <ralf@linux-mips.org>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/netrom/af_netrom.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `net/netrom/af_netrom.c`

**Changed lines:**
```diff
+	sock_hold(make);
```
