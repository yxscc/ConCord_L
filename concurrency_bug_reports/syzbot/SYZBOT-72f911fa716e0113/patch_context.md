# Patch Context: SYZBOT-72f911fa716e0113

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7314f5480f3e37e570104dc5e0f28823ef849e72

### Commit Message
```
[PATCH] netrom: fix locking in nr_find_socket()

nr_find_socket(), nr_find_peer() and nr_find_listener() lock the
sock after finding it in the global list. However, the call path
requires BH disabled for the sock lock consistently.

Actually the locking is unnecessary at this point, we can just hold
the sock refcnt to make sure it is not gone after we unlock the global
list, and lock it later only when needed.

Reported-and-tested-by: syzbot+f621cda8b7e598908efa@syzkaller.appspotmail.com
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/netrom/af_netrom.c | 15 ++++++++++-----
 1 file changed, 10 insertions(+), 5 deletions(-)
```

### File: `net/netrom/af_netrom.c`

**Changed lines:**
```diff
-			bh_lock_sock(s);
+			sock_hold(s);
-			bh_lock_sock(s);
+			sock_hold(s);
-			bh_lock_sock(s);
+			sock_hold(s);
-			bh_unlock_sock(sk);
+			sock_put(sk);
+		bh_lock_sock(sk);
+		sock_put(sk);
-			bh_unlock_sock(sk);
+			sock_put(sk);
+	bh_lock_sock(sk);
+
+	sock_put(sk);
```
