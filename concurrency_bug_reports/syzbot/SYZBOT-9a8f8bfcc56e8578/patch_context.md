# Patch Context: SYZBOT-9a8f8bfcc56e8578

## Section 1
- **Source**: https://github.com/chaudron/kernel_net/commit/4d6bfc26694d7728eab50c212e66c1731912b269

### Commit Message
```
[PATCH] net: openvswitch: silence suspicious RCU usage warning

Silence suspicious RCU usage warning in ovs_flow_tbl_masks_cache_resize()
by replacing rcu_dereference() with rcu_dereference_ovsl().

In addition, when creating a new datapath, make sure it's configured under
the ovs_lock.

Fixes: 9bf24f594c6a ("net: openvswitch: make masks cache size configurable")
Reported-by: syzbot+9a8f8bfcc56e8578016c@syzkaller.appspotmail.com
Signed-off-by: Eelco Chaudron <echaudro@redhat.com>
---
 net/openvswitch/datapath.c   | 8 ++++----
 net/openvswitch/flow_table.c | 2 +-
 2 files changed, 5 insertions(+), 5 deletions(-)
```

### File: `net/openvswitch/datapath.c`

**Changed lines:**
```diff
+	/* So far only local changes have been made, now need the lock. */
+	ovs_lock();
+
-	/* So far only local changes have been made, now need the lock. */
-	ovs_lock();
-
-		ovs_unlock();
+	ovs_unlock();
```

### File: `net/openvswitch/flow_table.c`

**Changed lines:**
```diff
-	struct mask_cache *mc = rcu_dereference(table->mask_cache);
+	struct mask_cache *mc = rcu_dereference_ovsl(table->mask_cache);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fea07a487c6dd422dc8837237c9d2bc7c33119af

### Commit Message
```
[PATCH] net: openvswitch: silence suspicious RCU usage warning

Silence suspicious RCU usage warning in ovs_flow_tbl_masks_cache_resize()
by replacing rcu_dereference() with rcu_dereference_ovsl().

In addition, when creating a new datapath, make sure it's configured under
the ovs_lock.

Fixes: 9bf24f594c6a ("net: openvswitch: make masks cache size configurable")
Reported-by: syzbot+9a8f8bfcc56e8578016c@syzkaller.appspotmail.com
Signed-off-by: Eelco Chaudron <echaudro@redhat.com>
Link: https://lore.kernel.org/r/160439190002.56943.1418882726496275961.stgit@ebuild
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/openvswitch/datapath.c   | 14 +++++++-------
 net/openvswitch/flow_table.c |  2 +-
 2 files changed, 8 insertions(+), 8 deletions(-)
```

### File: `net/openvswitch/datapath.c`

**Changed lines:**
```diff
-	err = ovs_dp_change(dp, a);
-	if (err)
-		goto err_destroy_meters;
-
+	err = ovs_dp_change(dp, a);
+	if (err)
+		goto err_unlock_and_destroy_meters;
+
-		ovs_unlock();
-		goto err_destroy_meters;
+		goto err_unlock_and_destroy_meters;
-err_destroy_meters:
+err_unlock_and_destroy_meters:
+	ovs_unlock();
```

### File: `net/openvswitch/flow_table.c`

**Changed lines:**
```diff
-	struct mask_cache *mc = rcu_dereference(table->mask_cache);
+	struct mask_cache *mc = rcu_dereference_ovsl(table->mask_cache);
```
