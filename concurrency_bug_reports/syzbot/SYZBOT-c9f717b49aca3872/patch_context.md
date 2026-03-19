# Patch Context: SYZBOT-c9f717b49aca3872

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=829385f08ae99740276cbd46c9db29764c519211

### Commit Message
```
[PATCH] strparser: Use delayed work instead of timer for msg timeout

Sock lock may be taken in the message timer function which is a
problem since timers run in BH. Instead of timers use delayed_work.

Reported-by: Eric Dumazet <eric.dumazet@gmail.com>
Fixes: bbb03029a899 ("strparser: Generalize strparser")
Signed-off-by: Tom Herbert <tom@quantonium.net>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 include/net/strparser.h   |  3 +--
 net/strparser/strparser.c | 17 ++++++++---------
 2 files changed, 9 insertions(+), 11 deletions(-)
```

### File: `include/net/strparser.h`

**Changed lines:**
```diff
-	struct timer_list msg_timer;
-	struct delayed_work delayed_work;
+	struct delayed_work msg_timer_work;
```

### File: `net/strparser/strparser.c`

**Changed lines:**
```diff
-	del_timer(&strp->msg_timer);
+	cancel_delayed_work(&strp->msg_timer_work);
-		mod_timer(&strp->msg_timer, timeo);
+		mod_delayed_work(strp_wq, &strp->msg_timer_work, timeo);
-		del_timer(&strp->msg_timer);
+		cancel_delayed_work(&strp->msg_timer_work);
-static void strp_msg_timeout(unsigned long arg)
+static void strp_msg_timeout(struct work_struct *w)
-	struct strparser *strp = (struct strparser *)arg;
+	struct strparser *strp = container_of(w, struct strparser,
+					      msg_timer_work.work);
-	setup_timer(&strp->msg_timer, strp_msg_timeout,
-		    (unsigned long)strp);
-
+	INIT_DELAYED_WORK(&strp->msg_timer_work, strp_msg_timeout);
-	del_timer_sync(&strp->msg_timer);
+	cancel_delayed_work_sync(&strp->msg_timer_work);
```
