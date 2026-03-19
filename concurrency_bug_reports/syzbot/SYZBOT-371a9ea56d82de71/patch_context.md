# Patch Context: SYZBOT-371a9ea56d82de71

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7db48e983930285b765743ebd665aecf9850582b

### Commit Message
```
[PATCH] tcp: annotate tp->copied_seq lockless reads

There are few places where we fetch tp->copied_seq while
this field can change from IRQ or other cpu.

We need to add READ_ONCE() annotations, and also make
sure write sides use corresponding WRITE_ONCE() to avoid
store-tearing.

Note that tcp_inq_hint() was already using READ_ONCE(tp->copied_seq)

Signed-off-by: Eric Dumazet <edumazet@google.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/ipv4/tcp.c           | 20 ++++++++++----------
 net/ipv4/tcp_diag.c      |  3 ++-
 net/ipv4/tcp_input.c     |  6 +++---
 net/ipv4/tcp_ipv4.c      |  2 +-
 net/ipv4/tcp_minisocks.c |  2 +-
 net/ipv4/tcp_output.c    |  2 +-
 net/ipv6/tcp_ipv6.c      |  2 +-
 7 files changed, 19 insertions(+), 18 deletions(-)
```

### File: `net/ipv4/tcp.c`

**Changed lines:**
```diff
-	return (READ_ONCE(tp->rcv_nxt) - tp->copied_seq >= target) ||
+	return (READ_ONCE(tp->rcv_nxt) - READ_ONCE(tp->copied_seq) >= target) ||
-		if (tp->urg_seq == tp->copied_seq &&
+		if (tp->urg_seq == READ_ONCE(tp->copied_seq) &&
-		answ = tp->urg_data && tp->urg_seq == tp->copied_seq;
+		answ = tp->urg_data && tp->urg_seq == READ_ONCE(tp->copied_seq);
-		tp->copied_seq = seq;
+		WRITE_ONCE(tp->copied_seq, seq);
-	tp->copied_seq = seq;
+	WRITE_ONCE(tp->copied_seq, seq);
-		tp->copied_seq = seq;
+		WRITE_ONCE(tp->copied_seq, seq);
-						++*seq;
+						WRITE_ONCE(*seq, *seq + 1);
-		*seq += used;
+		WRITE_ONCE(*seq, *seq + used);
-		++*seq;
+		WRITE_ONCE(*seq, *seq + 1);
-	tp->copied_seq = tp->rcv_nxt;
+	WRITE_ONCE(tp->copied_seq, tp->rcv_nxt);
```

### File: `net/ipv4/tcp_diag.c`

**Changed lines:**
```diff
-		r->idiag_rqueue = max_t(int, READ_ONCE(tp->rcv_nxt) - tp->copied_seq, 0);
+		r->idiag_rqueue = max_t(int, READ_ONCE(tp->rcv_nxt) -
+					     READ_ONCE(tp->copied_seq), 0);
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-		tp->copied_seq = tp->rcv_nxt;
+		WRITE_ONCE(tp->copied_seq, tp->rcv_nxt);
-		tp->copied_seq = tp->rcv_nxt;
+		WRITE_ONCE(tp->copied_seq, tp->rcv_nxt);
-			tp->copied_seq = tp->rcv_nxt;
+			WRITE_ONCE(tp->copied_seq, tp->rcv_nxt);
```

### File: `net/ipv4/tcp_ipv4.c`

**Changed lines:**
```diff
-				      tp->copied_seq, 0);
+				      READ_ONCE(tp->copied_seq), 0);
```

### File: `net/ipv4/tcp_minisocks.c`

**Changed lines:**
```diff
-	newtp->copied_seq = seq;
+	WRITE_ONCE(newtp->copied_seq, seq);
```

### File: `net/ipv4/tcp_output.c`

**Changed lines:**
```diff
-	tp->copied_seq = tp->rcv_nxt;
+	WRITE_ONCE(tp->copied_seq, tp->rcv_nxt);
```

### File: `net/ipv6/tcp_ipv6.c`

**Changed lines:**
```diff
-				      tp->copied_seq, 0);
+				      READ_ONCE(tp->copied_seq), 0);
```
