# Patch Context: SYZBOT-6720d64f31c081c2

## Section 1
- **Source**: https://github.com/congwang/linux/commit/3bdc54557462729d38fb921b272cff19361c50e8

### Commit Message
```
[PATCH] qrtr: orphan skb before queuing in xmit

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/qrtr/tun.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `net/qrtr/tun.c`

**Changed lines:**
```diff
+	skb_orphan(skb);
```

## Section 2
- **Source**: https://github.com/congwang/linux/commit/f744effc056385be0bfc94c447a018a0aa550d2f

### Commit Message
```
[PATCH] qrtr: orphan skb before queuing in xmit

Similar to tun_net_xmit(), we have to orphan the skb
before queuing it, otherwise we may use the socket when
purging the queue after it is freed by user-space.

Reported-and-tested-by: syzbot+6720d64f31c081c2f708@syzkaller.appspotmail.com
Fixes: 28fb4e59a47d ("net: qrtr: Expose tunneling endpoint to user space")
Cc: Bjorn Andersson <bjorn.andersson@linaro.org>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/qrtr/qrtr.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `net/qrtr/qrtr.c`

**Changed lines:**
```diff
+	sock_orphan(sk);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=af9f691f0f5bdd1ade65a7b84927639882d7c3e5

### Commit Message
```
[PATCH] qrtr: orphan socket in qrtr_release()

We have to detach sock from socket in qrtr_release(),
otherwise skb->sk may still reference to this socket
when the skb is released in tun->queue, particularly
sk->sk_wq still points to &sock->wq, which leads to
a UAF.

Reported-and-tested-by: syzbot+6720d64f31c081c2f708@syzkaller.appspotmail.com
Fixes: 28fb4e59a47d ("net: qrtr: Expose tunneling endpoint to user space")
Cc: Bjorn Andersson <bjorn.andersson@linaro.org>
Cc: Eric Dumazet <eric.dumazet@gmail.com>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Reviewed-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/qrtr/qrtr.c | 1 +
 1 file changed, 1 insertion(+)
```

### File: `net/qrtr/qrtr.c`

**Changed lines:**
```diff
+	sock_orphan(sk);
```
