# Patch Context: SYZBOT-23efc036180af75e

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=91fcfbe8852edb929ff8702534525031a15d0aa6

### Commit Message
```
[PATCH] rxrpc: Fix call crypto state cleanup

Fix the cleanup of the crypto state on a call after the call has been
disconnected.  As the call has been disconnected, its connection ref has
been discarded and so we can't go through that to get to the security ops
table.

Fix this by caching the security ops pointer in the rxrpc_call struct and
using that when freeing the call security state.  Also use this in other
places we're dealing with call-specific security.

The symptoms look like:

    BUG: KASAN: use-after-free in rxrpc_release_call+0xb2d/0xb60
    net/rxrpc/call_object.c:481
    Read of size 8 at addr ffff888062ffeb50 by task syz-executor.5/4764

Fixes: 1db88c534371 ("rxrpc: Fix -Wframe-larger-than= warnings from on-stack crypto")
Reported-by: syzbot+eed305768ece6682bb7f@syzkaller.appspotmail.com
Signed-off-by: David Howells <dhowells@redhat.com>
---
 net/rxrpc/ar-internal.h | 1 +
 net/rxrpc/call_accept.c | 1 +
 net/rxrpc/call_object.c | 6 +++---
 net/rxrpc/conn_client.c | 3 +++
 net/rxrpc/recvmsg.c     | 6 +++---
 net/rxrpc/sendmsg.c     | 2 +-
 6 files changed, 12 insertions(+), 7 deletions(-)
```

### File: `net/rxrpc/ar-internal.h`

**Changed lines:**
```diff
+	const struct rxrpc_security *security;	/* applied security module */
```

### File: `net/rxrpc/call_accept.c`

**Changed lines:**
```diff
+	call->security = conn->security;
```

### File: `net/rxrpc/call_object.c`

**Changed lines:**
```diff
-	if (conn) {
+	if (conn)
-		conn->security->free_call_crypto(call);
-	}
+	if (call->security)
+		call->security->free_call_crypto(call);
```

### File: `net/rxrpc/conn_client.c`

**Changed lines:**
```diff
+		call->security = candidate->security;
+	call->security = candidate->security;
+	call->security = conn->security;
```

### File: `net/rxrpc/recvmsg.c`

**Changed lines:**
```diff
-	return call->conn->security->verify_packet(call, skb, offset, len,
-						   seq, cksum);
+	return call->security->verify_packet(call, skb, offset, len,
+					     seq, cksum);
-	call->conn->security->locate_data(call, skb, _offset, _len);
+	call->security->locate_data(call, skb, _offset, _len);
```

### File: `net/rxrpc/sendmsg.c`

**Changed lines:**
```diff
-			ret = conn->security->secure_packet(
+			ret = call->security->secure_packet(
```
