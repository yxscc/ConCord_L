# Patch Context: SYZBOT-799dafde02867958

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=60c2530696320ee6ffe4491c17079fa403790c98

### Commit Message
```
[PATCH] tipc: fix race between poll() and setsockopt()

Letting tipc_poll() dereference a socket's pointer to struct tipc_group
entails a race risk, as the group item may be deleted in a concurrent
tipc_sk_join() or tipc_sk_leave() thread.

We now move the 'open' flag in struct tipc_group to struct tipc_sock,
and let the former retain only a pointer to the moved field. This will
eliminate the race risk.

Reported-by: syzbot+799dafde0286795858ac@syzkaller.appspotmail.com
Signed-off-by: Jon Maloy <jon.maloy@ericsson.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/tipc/group.c  | 19 ++++++++-----------
 net/tipc/group.h  |  4 ++--
 net/tipc/socket.c |  7 +++----
 3 files changed, 13 insertions(+), 17 deletions(-)
```

### File: `net/tipc/group.c`

**Changed lines:**
```diff
+	bool *open;
-	bool open;
-bool tipc_group_is_open(struct tipc_group *grp)
-{
-	return grp->open;
-}
-
-	m->group->open = true;
+	*m->group->open = true;
-				     struct tipc_group_req *mreq)
+				     struct tipc_group_req *mreq,
+				     bool *group_is_open)
+	grp->open = group_is_open;
-	grp->open = false;
+	*grp->open = false;
-		grp->open = false;
+		*grp->open = false;
-		m->group->open = true;
+		*m->group->open = true;
```

### File: `net/tipc/group.h`

**Changed lines:**
```diff
-				     struct tipc_group_req *mreq);
+				     struct tipc_group_req *mreq,
+				     bool *group_is_open);
-bool tipc_group_is_open(struct tipc_group *grp);
```

### File: `net/tipc/socket.c`

**Changed lines:**
```diff
+	bool group_is_open;
-	struct tipc_group *grp;
-		grp = tsk->group;
-		if ((!grp || tipc_group_is_open(grp)) && !tsk->cong_link_cnt)
+		if (tsk->group_is_open && !tsk->cong_link_cnt)
-	grp = tipc_group_create(net, tsk->portid, mreq);
+	grp = tipc_group_create(net, tsk->portid, mreq, &tsk->group_is_open);
```
