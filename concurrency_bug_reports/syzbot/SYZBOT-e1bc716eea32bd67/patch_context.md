# Patch Context: SYZBOT-e1bc716eea32bd67

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e233df01576bba9f5bafacccd571353b72152bd5

### Commit Message
```
[PATCH] tipc: fix a dangling pointer

tsk->group is set to grp earlier, but we forget to unset it
after grp is freed.

Fixes: 75da2163dbb6 ("tipc: introduce communication groups")
Reported-by: syzkaller bot
Cc: Jon Maloy <jon.maloy@ericsson.com>
Cc: Ying Xue <ying.xue@windriver.com>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/tipc/socket.c | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

### File: `net/tipc/socket.c`

**Changed lines:**
```diff
-	if (rc)
+	if (rc) {
+		tsk->group = NULL;
+	}
```
