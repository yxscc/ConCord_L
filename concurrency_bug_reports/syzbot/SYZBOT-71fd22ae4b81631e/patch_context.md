# Patch Context: SYZBOT-71fd22ae4b81631e

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bfb4fb77f9a8ce33ce357224569eae5564eec573

### Commit Message
```
[PATCH] team: replace team lock with rtnl lock

syszbot reports various ordering issues for lower instance locks and
team lock. Switch to using rtnl lock for protecting team device,
similar to bonding. Based on the patch by Tetsuo Handa.

Cc: Jiri Pirko <jiri@resnulli.us>
Cc: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Reported-by: syzbot+705c61d60b091ef42c04@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=705c61d60b091ef42c04
Reported-by: syzbot+71fd22ae4b81631e22fd@syzkaller.appspotmail.com
Closes: https://syzkaller.appspot.com/bug?extid=71fd22ae4b81631e22fd
Fixes: 6b1d3c5f675c ("team: grab team lock during team_change_rx_flags")
Link: https://lkml.kernel.org/r/ZoZ2RH9BcahEB9Sb@nanopsycho.orion
Signed-off-by: Stanislav Fomichev <sdf@fomichev.me>
Link: https://patch.msgid.link/20250623153147.3413631-1-sdf@fomichev.me
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 drivers/net/team/team_core.c              | 96 +++++++++++------------
 drivers/net/team/team_mode_activebackup.c |  3 +-
 drivers/net/team/team_mode_loadbalance.c  | 13 ++-
 include/linux/if_team.h                   |  3 -
 4 files changed, 50 insertions(+), 65 deletions(-)
```

### File: `drivers/net/team/team_core.c`

**Changed lines:**
```diff
- * by team->lock.
+ * by RTNL.
-	lockdep_register_key(&team->team_lock_key);
-	__mutex_init(&team->lock, "team->team_lock_key", &team->team_lock_key);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	lockdep_unregister_key(&team->team_lock_key);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_lock(&team->lock);
-	mutex_unlock(&team->lock);
-	/*
-	 * Alhough this is reader, it's guarded by team lock. It's not possible
-	 * to traverse list in reverse under rcu_read_lock
-	 */
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	mutex_unlock(&team->lock);
-	/*
-	 * Alhough this is reader, it's guarded by team lock. It's not possible
-	 * to traverse list in reverse under rcu_read_lock
-	 */
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	mutex_unlock(&team->lock);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
-	mutex_unlock(&team->lock);
-	mutex_lock(&team->lock);
+	ASSERT_RTNL();
+
... (truncated)
```

### File: `drivers/net/team/team_mode_activebackup.c`

**Changed lines:**
```diff
-	active_port = rcu_dereference_protected(ab_priv(team)->active_port,
-						lockdep_is_held(&team->lock));
+	active_port = rtnl_dereference(ab_priv(team)->active_port);
```

### File: `drivers/net/team/team_mode_loadbalance.c`

**Changed lines:**
```diff
-		orig_fp = rcu_dereference_protected(lb_priv->fp,
-						lockdep_is_held(&team->lock));
+		orig_fp = rtnl_dereference(lb_priv->fp);
-	fp = rcu_dereference_protected(lb_priv->fp,
-				       lockdep_is_held(&team->lock));
+	fp = rtnl_dereference(lb_priv->fp);
-	func = rcu_dereference_protected(lb_priv->select_tx_port_func,
-					 lockdep_is_held(&team->lock));
+	func = rtnl_dereference(lb_priv->select_tx_port_func);
-	if (!mutex_trylock(&team->lock)) {
+	if (!rtnl_trylock()) {
-	mutex_unlock(&team->lock);
+	rtnl_unlock();
```

### File: `include/linux/if_team.h`

**Changed lines:**
```diff
-	struct mutex lock; /* used for overall locking, e.g. port lists write */
-
-	struct lock_class_key team_lock_key;
```
