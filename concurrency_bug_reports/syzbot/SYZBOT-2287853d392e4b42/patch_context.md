# Patch Context: SYZBOT-2287853d392e4b42

## Section 1
- **Source**: https://github.com/congwang/linux/commit/fa181da2ce00ae8a396daf55e46f5cc08f201e34

### Commit Message
```
[PATCH] net_sched: defer tcf_idr_insert() as late as possible

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 include/net/act_api.h      |  2 --
 net/sched/act_api.c        | 38 ++++++++++++++++++++------------------
 net/sched/act_bpf.c        |  4 +---
 net/sched/act_connmark.c   |  1 -
 net/sched/act_csum.c       |  3 ---
 net/sched/act_ct.c         |  2 --
 net/sched/act_ctinfo.c     |  3 ---
 net/sched/act_gact.c       |  2 --
 net/sched/act_gate.c       |  3 ---
 net/sched/act_ife.c        |  3 ---
 net/sched/act_ipt.c        |  2 --
 net/sched/act_mirred.c     |  2 --
 net/sched/act_mpls.c       |  2 --
 net/sched/act_nat.c        |  3 ---
 net/sched/act_pedit.c      |  2 --
 net/sched/act_police.c     |  2 --
 net/sched/act_sample.c     |  2 --
 net/sched/act_simple.c     |  2 --
 net/sched/act_skbedit.c    |  2 --
 net/sched/act_skbmod.c     |  2 --
 net/sched/act_tunnel_key.c |  3 ---
 net/sched/act_vlan.c       |  2 --
 22 files changed, 21 insertions(+), 66 deletions(-)
```

### File: `include/net/act_api.h`

**Changed lines:**
```diff
-void tcf_idr_insert(struct tc_action_net *tn, struct tc_action *a);
-
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
-void tcf_idr_insert(struct tc_action_net *tn, struct tc_action *a)
-{
-	struct tcf_idrinfo *idrinfo = tn->idrinfo;
-
-	mutex_lock(&idrinfo->lock);
-	/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc */
-	WARN_ON(!IS_ERR(idr_replace(&idrinfo->action_idr, a, a->tcfa_index)));
-	mutex_unlock(&idrinfo->lock);
-}
-EXPORT_SYMBOL(tcf_idr_insert);
-
+static void tcf_idr_insert(struct tc_action *a)
+{
+	struct tcf_idrinfo *idrinfo = a->idrinfo;
+
+	mutex_lock(&idrinfo->lock);
+	/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc */
+	WARN_ON(!IS_ERR(idr_replace(&idrinfo->action_idr, a, a->tcfa_index)));
+	mutex_unlock(&idrinfo->lock);
+}
+
+	if (TC_ACT_EXT_CMP(a->tcfa_action, TC_ACT_GOTO_CHAIN) &&
+	    !rcu_access_pointer(a->goto_chain)) {
+		tcf_action_destroy_1(a, bind);
+		NL_SET_ERR_MSG(extack, "can't use goto chain with NULL chain");
+		return ERR_PTR(-EINVAL);
+	}
+
+	if (err == ACT_P_CREATED)
+		tcf_idr_insert(a);
+
-	if (TC_ACT_EXT_CMP(a->tcfa_action, TC_ACT_GOTO_CHAIN) &&
-	    !rcu_access_pointer(a->goto_chain)) {
-		tcf_action_destroy_1(a, bind);
-		NL_SET_ERR_MSG(extack, "can't use goto chain with NULL chain");
-		return ERR_PTR(-EINVAL);
-	}
-
```

### File: `net/sched/act_bpf.c`

**Changed lines:**
```diff
-	if (res == ACT_P_CREATED) {
-		tcf_idr_insert(tn, *act);
-	} else {
+	if (res != ACT_P_CREATED) {
```

### File: `net/sched/act_connmark.c`

**Changed lines:**
```diff
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_csum.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_ct.c`

**Changed lines:**
```diff
-	if (res == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_ctinfo.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_gact.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_gate.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_ife.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_ipt.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_mirred.c`

**Changed lines:**
```diff
-
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_mpls.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_nat.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_pedit.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_police.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_sample.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_simple.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_skbedit.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_skbmod.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

### File: `net/sched/act_tunnel_key.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
-
```

### File: `net/sched/act_vlan.c`

**Changed lines:**
```diff
-	if (ret == ACT_P_CREATED)
-		tcf_idr_insert(tn, *a);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=4e8ddd7f1758ca4ddd0c1f7cf3e66fce736241d2

### Commit Message
```
[PATCH] net: sched: don't release reference on action overwrite

Return from action init function with reference to action taken,
even when overwriting existing action.

Action init API initializes its fourth argument (pointer to pointer to tc
action) to either existing action with same index or newly created action.
In case of existing index(and bind argument is zero), init function returns
without incrementing action reference counter. Caller of action init then
proceeds working with action, without actually holding reference to it.
This means that action could be deleted concurrently.

Change action init behavior to always take reference to action before
returning successfully, in order to protect from concurrent deletion.

Reviewed-by: Marcelo Ricardo Leitner <marcelo.leitner@gmail.com>
Signed-off-by: Vlad Buslov <vladbu@mellanox.com>
Signed-off-by: Jiri Pirko <jiri@mellanox.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/sched/act_api.c        |  2 --
 net/sched/act_bpf.c        |  8 ++++----
 net/sched/act_connmark.c   |  5 +++--
 net/sched/act_csum.c       |  8 ++++----
 net/sched/act_gact.c       |  5 +++--
 net/sched/act_ife.c        | 10 +++++-----
 net/sched/act_ipt.c        |  5 +++--
 net/sched/act_mirred.c     |  5 ++---
 net/sched/act_nat.c        |  5 +++--
 net/sched/act_pedit.c      |  2 +-
 net/sched/act_police.c     |  8 +++-----
 net/sched/act_sample.c     |  8 +++-----
 net/sched/act_simple.c     |  5 +++--
 net/sched/act_skbedit.c    |  5 +++--
 net/sched/act_skbmod.c     |  8 +++-----
 net/sched/act_tunnel_key.c | 11 ++++-------
 net/sched/act_vlan.c       |  8 +++-----
 17 files changed, 50 insertions(+), 58 deletions(-)
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
-		if (ovr)
-			refcount_inc(&act->tcfa_refcnt);
```

### File: `net/sched/act_bpf.c`

**Changed lines:**
```diff
-		tcf_idr_release(*act, bind);
-		if (!replace)
+		if (!replace) {
+			tcf_idr_release(*act, bind);
+		}
-	if (res == ACT_P_CREATED)
-		tcf_idr_release(*act, bind);
+	tcf_idr_release(*act, bind);
```

### File: `net/sched/act_connmark.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_csum.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
-		if (ret == ACT_P_CREATED)
-			tcf_idr_release(*a, bind);
+		tcf_idr_release(*a, bind);
```

### File: `net/sched/act_gact.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_ife.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr) {
-			kfree(p);
-			return -EEXIST;
-		}
+		kfree(p);
+		return -EEXIST;
+			tcf_idr_release(*a, bind);
+
```

### File: `net/sched/act_ipt.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_mirred.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr)
-			return -EEXIST;
+		return -EEXIST;
```

### File: `net/sched/act_nat.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_pedit.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
+			tcf_idr_release(*a, bind);
```

### File: `net/sched/act_police.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr)
-			return -EEXIST;
+		return -EEXIST;
-	if (ret == ACT_P_CREATED)
-		tcf_idr_release(*a, bind);
+	tcf_idr_release(*a, bind);
```

### File: `net/sched/act_sample.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr)
-			return -EEXIST;
+		return -EEXIST;
-		if (ret == ACT_P_CREATED)
-			tcf_idr_release(*a, bind);
+		tcf_idr_release(*a, bind);
```

### File: `net/sched/act_simple.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_skbedit.c`

**Changed lines:**
```diff
-		tcf_idr_release(*a, bind);
-		if (!ovr)
+		if (!ovr) {
+			tcf_idr_release(*a, bind);
+		}
```

### File: `net/sched/act_skbmod.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr)
-			return -EEXIST;
+		return -EEXIST;
-		if (ret == ACT_P_CREATED)
-			tcf_idr_release(*a, bind);
+		tcf_idr_release(*a, bind);
```

### File: `net/sched/act_tunnel_key.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr) {
-			NL_SET_ERR_MSG(extack, "TC IDR already exists");
-			return -EEXIST;
-		}
+		NL_SET_ERR_MSG(extack, "TC IDR already exists");
+		return -EEXIST;
-		if (ret == ACT_P_CREATED)
-			tcf_idr_release(*a, bind);
+		tcf_idr_release(*a, bind);
```

### File: `net/sched/act_vlan.c`

**Changed lines:**
```diff
-	} else {
+	} else if (!ovr) {
-		if (!ovr)
-			return -EEXIST;
+		return -EEXIST;
-		if (ret == ACT_P_CREATED)
-			tcf_idr_release(*a, bind);
+		tcf_idr_release(*a, bind);
```

## Section 3
- **Source**: https://github.com/congwang/linux/commit/9745d92766a7498ec9b2c100ef54fea0937ba23d

### Commit Message
```
[PATCH] net_sched: check error pointer in tcf_del_walker()

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/sched/act_api.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
+		if (IS_ERR(p))
+			continue;
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0fedc63fadf0404a729e73a35349481c8009c02f

### Commit Message
```
[PATCH] net_sched: commit action insertions together

syzbot is able to trigger a failure case inside the loop in
tcf_action_init(), and when this happens we clean up with
tcf_action_destroy(). But, as these actions are already inserted
into the global IDR, other parallel process could free them
before tcf_action_destroy(), then we will trigger a use-after-free.

Fix this by deferring the insertions even later, after the loop,
and committing all the insertions in a separate loop, so we will
never fail in the middle of the insertions any more.

One side effect is that the window between alloction and final
insertion becomes larger, now it is more likely that the loop in
tcf_del_walker() sees the placeholder -EBUSY pointer. So we have
to check for error pointer in tcf_del_walker().

Reported-and-tested-by: syzbot+2287853d392e4b42374a@syzkaller.appspotmail.com
Fixes: 0190c1d452a9 ("net: sched: atomically check-allocate action")
Cc: Vlad Buslov <vladbu@mellanox.com>
Cc: Jamal Hadi Salim <jhs@mojatatu.com>
Cc: Jiri Pirko <jiri@resnulli.us>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/sched/act_api.c | 32 +++++++++++++++++++++++---------
 1 file changed, 23 insertions(+), 9 deletions(-)
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
+		if (IS_ERR(p))
+			continue;
-static void tcf_idr_insert(struct tc_action *a)
+static void tcf_idr_insert_many(struct tc_action *actions[])
-	struct tcf_idrinfo *idrinfo = a->idrinfo;
+	int i;
-	mutex_lock(&idrinfo->lock);
-	/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc */
-	WARN_ON(!IS_ERR(idr_replace(&idrinfo->action_idr, a, a->tcfa_index)));
-	mutex_unlock(&idrinfo->lock);
+	for (i = 0; i < TCA_ACT_MAX_PRIO; i++) {
+		struct tc_action *a = actions[i];
+		struct tcf_idrinfo *idrinfo;
+
+		if (!a)
+			continue;
+		idrinfo = a->idrinfo;
+		mutex_lock(&idrinfo->lock);
+		/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc if
+		 * it is just created, otherwise this is just a nop.
+		 */
+		idr_replace(&idrinfo->action_idr, a, a->tcfa_index);
+		mutex_unlock(&idrinfo->lock);
+	}
-	if (err == ACT_P_CREATED)
-		tcf_idr_insert(a);
-
+	/* We have to commit them all together, because if any error happened in
+	 * between, we could not handle the failure gracefully.
+	 */
+	tcf_idr_insert_many(actions);
+
```

## Section 5
- **Source**: https://github.com/congwang/linux/commit/d77fa51b10da4b9de40d6aaf83a031af61e53cc3

### Commit Message
```
[PATCH] net_sched: group action insertions together

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/sched/act_api.c | 30 +++++++++++++++++++++---------
 1 file changed, 21 insertions(+), 9 deletions(-)
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
-static void tcf_idr_insert(struct tc_action *a)
+static void tcf_idr_insert_many(struct tc_action *actions[])
-	struct tcf_idrinfo *idrinfo = a->idrinfo;
+	int i;
-	mutex_lock(&idrinfo->lock);
-	/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc */
-	WARN_ON(!IS_ERR(idr_replace(&idrinfo->action_idr, a, a->tcfa_index)));
-	mutex_unlock(&idrinfo->lock);
+	for (i = 0; i < TCA_ACT_MAX_PRIO; i++) {
+		struct tc_action *a = actions[i];
+		struct tcf_idrinfo *idrinfo;
+
+		if (!a)
+			continue;
+		idrinfo = a->idrinfo;
+		mutex_lock(&idrinfo->lock);
+		/* Replace ERR_PTR(-EBUSY) allocated by tcf_idr_check_alloc if
+		 * it is just created, otherwise this is just a nop.
+		 */
+		idr_replace(&idrinfo->action_idr, a, a->tcfa_index);
+		mutex_unlock(&idrinfo->lock);
+	}
-	if (err == ACT_P_CREATED)
-		tcf_idr_insert(a);
-
+	/* We have to commit all together, if any error happen in between, we
+	 * could not handle the failure gracefully.
+	 */
+	tcf_idr_insert_many(actions);
+
```

## Section 6
- **Source**: https://github.com/congwang/linux/commit/2092bf068071373963bd59922c4a69a11875e532

### Commit Message
```
[PATCH] net_sched: check error pointer in tcf_del_walker()

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 net/sched/act_api.c | 5 +++++
 1 file changed, 5 insertions(+)
```

### File: `net/sched/act_api.c`

**Changed lines:**
```diff
+retry:
+		if (IS_ERR(p)) {
+			mutex_unlock(&idrinfo->lock);
+			goto retry;
+		}
```
