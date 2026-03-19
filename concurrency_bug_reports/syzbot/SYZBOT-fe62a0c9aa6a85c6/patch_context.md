# Patch Context: SYZBOT-fe62a0c9aa6a85c6

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bab1be79a5169ac748d8292b20c86d874022d7ba

### Commit Message
```
[PATCH] sctp: hold transport before accessing its asoc in
 sctp_transport_get_next

As Marcelo noticed, in sctp_transport_get_next, it is iterating over
transports but then also accessing the association directly, without
checking any refcnts before that, which can cause an use-after-free
Read.

So fix it by holding transport before accessing the association. With
that, sctp_transport_hold calls can be removed in the later places.

Fixes: 626d16f50f39 ("sctp: export some apis or variables for sctp_diag and reuse some for proc")
Reported-by: syzbot+fe62a0c9aa6a85c6de16@syzkaller.appspotmail.com
Signed-off-by: Xin Long <lucien.xin@gmail.com>
Acked-by: Neil Horman <nhorman@tuxdriver.com>
Acked-by: Marcelo Ricardo Leitner <marcelo.leitner@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/sctp/proc.c   |  4 ----
 net/sctp/socket.c | 22 +++++++++++++++-------
 2 files changed, 15 insertions(+), 11 deletions(-)
```

### File: `net/sctp/proc.c`

**Changed lines:**
```diff
-	if (!sctp_transport_hold(transport))
-		return 0;
-	if (!sctp_transport_hold(transport))
-		return 0;
```

### File: `net/sctp/socket.c`

**Changed lines:**
```diff
+		if (!sctp_transport_hold(t))
+			continue;
+
+
+		sctp_transport_put(t);
-	void *obj = SEQ_START_TOKEN;
+	struct sctp_transport *t;
-	while (pos && (obj = sctp_transport_get_next(net, iter)) &&
-	       !IS_ERR(obj))
-		pos--;
+	if (!pos)
+		return SEQ_START_TOKEN;
-	return obj;
+	while ((t = sctp_transport_get_next(net, iter)) && !IS_ERR(t)) {
+		if (!--pos)
+			break;
+		sctp_transport_put(t);
+	}
+
+	return t;
-		if (!sctp_transport_hold(tsp))
-			continue;
```
