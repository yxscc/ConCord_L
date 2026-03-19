# Patch Context: SYZBOT-7d941e89dd48bcf4

## Section 1
- **Source**: https://github.com/congwang/linux/commit/4a4e3b44434bbe02504977fdff39e89fc41062a2

### Commit Message
```
[PATCH] rtnetlink: use rwsem to protect rtnl_af_ops list

Signed-off-by: Cong Wang <cong.wang@bytedance.com>
---
 net/core/rtnetlink.c | 66 +++++++++++++++++++++-----------------------
 1 file changed, 32 insertions(+), 34 deletions(-)
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
+static DECLARE_RWSEM(af_ops_sem);
-	rtnl_lock();
-	list_add_tail_rcu(&ops->list, &rtnl_af_ops);
-	rtnl_unlock();
+	down_write(&af_ops_sem);
+	list_add_tail(&ops->list, &rtnl_af_ops);
+	up_write(&af_ops_sem);
-	rtnl_lock();
-	list_del_rcu(&ops->list);
-	rtnl_unlock();
-
-	synchronize_rcu();
+	down_write(&af_ops_sem);
+	list_del(&ops->list);
+	up_write(&af_ops_sem);
-	rcu_read_lock();
-	list_for_each_entry_rcu(af_ops, &rtnl_af_ops, list) {
+	down_read(&af_ops_sem);
+	list_for_each_entry(af_ops, &rtnl_af_ops, list) {
-	rcu_read_unlock();
+	up_read(&af_ops_sem);
-	list_for_each_entry_rcu(af_ops, &rtnl_af_ops, list) {
+	list_for_each_entry(af_ops, &rtnl_af_ops, list) {
-	rcu_read_lock();
+	down_read(&af_ops_sem);
-		goto nla_put_failure_rcu;
-	rcu_read_unlock();
+		goto nla_put_failure_sem;
+	up_read(&af_ops_sem);
-nla_put_failure_rcu:
-	rcu_read_unlock();
+nla_put_failure_sem:
+	up_read(&af_ops_sem);
-			rcu_read_lock();
+			down_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
-					rcu_read_unlock();
+					up_read(&af_ops_sem);
-			rcu_read_unlock();
+			up_read(&af_ops_sem);
-			rcu_read_lock();
-
+			down_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
-			rcu_read_unlock();
+			up_read(&af_ops_sem);
... (truncated)
```

## Section 2
- **Source**: https://github.com/congwang/linux/commit/2e5a93cb61d716725501d3a4999abcc9207de3a5

### Commit Message
```
[PATCH] rtnetlink: avoid RCU read lock when holding RTNL

Signed-off-by: Cong Wang <cong.wang@bytedance.com>
---
 net/core/rtnetlink.c | 26 +++++++-------------------
 net/ipv4/devinet.c   |  4 ++--
 2 files changed, 9 insertions(+), 21 deletions(-)
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
-	list_for_each_entry_rcu(ops, &rtnl_af_ops, list) {
+	ASSERT_RTNL();
+
+	list_for_each_entry(ops, &rtnl_af_ops, list) {
-			rcu_read_lock();
-			if (!af_ops) {
-				rcu_read_unlock();
+			if (!af_ops)
-			}
-			if (!af_ops->set_link_af) {
-				rcu_read_unlock();
+			if (!af_ops->set_link_af)
-			}
-				if (err < 0) {
-					rcu_read_unlock();
+				if (err < 0)
-				}
-
-			rcu_read_unlock();
-			rcu_read_lock();
-
-			if (err < 0) {
-				rcu_read_unlock();
+			if (err < 0)
-			}
-			rcu_read_unlock();
```

### File: `net/ipv4/devinet.c`

**Changed lines:**
```diff
-	if (dev && !__in_dev_get_rcu(dev))
+	if (dev && !__in_dev_get_rtnl(dev))
-	struct in_device *in_dev = __in_dev_get_rcu(dev);
+	struct in_device *in_dev = __in_dev_get_rtnl(dev);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=f185de28d9ae6c978135993769352e523ee8df06

### Commit Message
```
[PATCH] mld: add new workqueues for process mld events

When query/report packets are received, mld module processes them.
But they are processed under BH context so it couldn't use sleepable
functions. So, in order to switch context, the two workqueues are
added which processes query and report event.

In the struct inet6_dev, mc_{query | report}_queue are added so it
is per-interface queue.
And mc_{query | report}_work are workqueue structure.

When the query or report event is received, skb is queued to proper
queue and worker function is scheduled immediately.
Workqueues and queues are protected by spinlock, which is
mc_{query | report}_lock, and worker functions are protected by RTNL.

Suggested-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: Taehee Yoo <ap420073@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 include/net/if_inet6.h |   9 +-
 include/net/mld.h      |   3 +
 net/ipv6/icmp.c        |   4 +-
 net/ipv6/mcast.c       | 280 +++++++++++++++++++++++++++++------------
 4 files changed, 210 insertions(+), 86 deletions(-)
```

### File: `include/net/if_inet6.h`

**Changed lines:**
```diff
-	spinlock_t		mca_lock;
+	struct delayed_work	mc_query_work;	/* mld query work */
+	struct delayed_work	mc_report_work;	/* mld report work */
+
+	struct sk_buff_head	mc_query_queue;		/* mld query queue */
+	struct sk_buff_head	mc_report_queue;	/* mld report queue */
+
+	spinlock_t		mc_query_lock;	/* mld query queue lock */
+	spinlock_t		mc_report_lock;	/* mld query report lock */
```

### File: `include/net/mld.h`

**Changed lines:**
```diff
+#define MLD_MAX_QUEUE		8
+#define MLD_MAX_SKBS		32
+
```

### File: `net/ipv6/icmp.c`

**Changed lines:**
```diff
-		break;
+		return 0;
-		break;
+		return 0;
```

### File: `net/ipv6/mcast.c`

**Changed lines:**
```diff
-		newpsl = sock_kmalloc(sk, IP6_SFLSIZE(count), GFP_ATOMIC);
+		newpsl = sock_kmalloc(sk, IP6_SFLSIZE(count), GFP_KERNEL);
-							  GFP_ATOMIC);
+							  GFP_KERNEL);
-	spin_lock_bh(&mc->mca_lock);
-	spin_unlock_bh(&mc->mca_lock);
-	spin_lock_bh(&mc->mca_lock);
-	spin_unlock_bh(&mc->mca_lock);
-	spin_lock_bh(&mc->mca_lock);
-	spin_unlock_bh(&mc->mca_lock);
-	pmc = kzalloc(sizeof(*pmc), GFP_ATOMIC);
+	pmc = kzalloc(sizeof(*pmc), GFP_KERNEL);
-	spin_lock_bh(&im->mca_lock);
-	spin_lock_init(&pmc->mca_lock);
-	spin_unlock_bh(&im->mca_lock);
-	spin_lock_bh(&im->mca_lock);
-	spin_unlock_bh(&im->mca_lock);
-		spin_lock_bh(&pmc->mca_lock);
-		spin_unlock_bh(&pmc->mca_lock);
+static void mld_clear_query(struct inet6_dev *idev)
+{
+	struct sk_buff *skb;
+
+	spin_lock_bh(&idev->mc_query_lock);
+	while ((skb = __skb_dequeue(&idev->mc_query_queue)))
+		kfree_skb(skb);
+	spin_unlock_bh(&idev->mc_query_lock);
+}
+
+static void mld_clear_report(struct inet6_dev *idev)
+{
+	struct sk_buff *skb;
+
+	spin_lock_bh(&idev->mc_report_lock);
+	while ((skb = __skb_dequeue(&idev->mc_report_queue)))
+		kfree_skb(skb);
+	spin_unlock_bh(&idev->mc_report_lock);
+}
+
-	mc = kzalloc(sizeof(*mc), GFP_ATOMIC);
+	mc = kzalloc(sizeof(*mc), GFP_KERNEL);
-	spin_lock_init(&mc->mca_lock);
-				spin_lock_bh(&mc->mca_lock);
-				spin_unlock_bh(&mc->mca_lock);
+static void mld_query_stop_work(struct inet6_dev *idev)
+{
+	spin_lock_bh(&idev->mc_query_lock);
+	if (cancel_delayed_work(&idev->mc_query_work))
+		__in6_dev_put(idev);
+	spin_unlock_bh(&idev->mc_query_lock);
... (truncated)
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a100243d95a60d74ae9bb9df1f5f2192e9aed6a7

### Commit Message
```
[PATCH] rtnetlink: avoid RCU read lock when holding RTNL

When we call af_ops->set_link_af() we hold a RCU read lock
as we retrieve af_ops from the RCU protected list, but this
is unnecessary because we already hold RTNL lock, which is
the writer lock for protecting rtnl_af_ops, so it is safer
than RCU read lock. Similar for af_ops->validate_link_af().

This was not a problem until we begin to take mutex lock
down the path of ->set_link_af() in __ipv6_dev_mc_dec()
recently. We can just drop the RCU read lock there and
assert RTNL lock.

Reported-and-tested-by: syzbot+7d941e89dd48bcf42573@syzkaller.appspotmail.com
Fixes: 63ed8de4be81 ("mld: add mc_lock for protecting per-interface mld data")
Tested-by: Taehee Yoo <ap420073@gmail.com>
Signed-off-by: Cong Wang <cong.wang@bytedance.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/core/rtnetlink.c | 26 +++++++-------------------
 net/ipv4/devinet.c   |  4 ++--
 2 files changed, 9 insertions(+), 21 deletions(-)
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
-	list_for_each_entry_rcu(ops, &rtnl_af_ops, list) {
+	ASSERT_RTNL();
+
+	list_for_each_entry(ops, &rtnl_af_ops, list) {
-			rcu_read_lock();
-			if (!af_ops) {
-				rcu_read_unlock();
+			if (!af_ops)
-			}
-			if (!af_ops->set_link_af) {
-				rcu_read_unlock();
+			if (!af_ops->set_link_af)
-			}
-				if (err < 0) {
-					rcu_read_unlock();
+				if (err < 0)
-				}
-
-			rcu_read_unlock();
-			rcu_read_lock();
-
-			if (err < 0) {
-				rcu_read_unlock();
+			if (err < 0)
-			}
-			rcu_read_unlock();
```

### File: `net/ipv4/devinet.c`

**Changed lines:**
```diff
-	if (dev && !__in_dev_get_rcu(dev))
+	if (dev && !__in_dev_get_rtnl(dev))
-	struct in_device *in_dev = __in_dev_get_rcu(dev);
+	struct in_device *in_dev = __in_dev_get_rtnl(dev);
```

## Section 5
- **Source**: https://github.com/congwang/linux/commit/fc69eb8d356e360988b18f21f3b2e3cc65e8e43c

### Commit Message
```
[PATCH] rtnetlink: use rwsem to protect rtnl_af_ops list

Reported-and-tested-by: syzbot+7d941e89dd48bcf42573@syzkaller.appspotmail.com
Signed-off-by: Cong Wang <cong.wang@bytedance.com>
---
 net/core/rtnetlink.c | 68 +++++++++++++++++++++-----------------------
 1 file changed, 33 insertions(+), 35 deletions(-)
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
+static DECLARE_RWSEM(af_ops_sem);
-	list_for_each_entry_rcu(ops, &rtnl_af_ops, list) {
+	list_for_each_entry(ops, &rtnl_af_ops, list) {
-	rtnl_lock();
-	list_add_tail_rcu(&ops->list, &rtnl_af_ops);
-	rtnl_unlock();
+	down_write(&af_ops_sem);
+	list_add_tail(&ops->list, &rtnl_af_ops);
+	up_write(&af_ops_sem);
-	rtnl_lock();
-	list_del_rcu(&ops->list);
-	rtnl_unlock();
-
-	synchronize_rcu();
+	down_write(&af_ops_sem);
+	list_del(&ops->list);
+	up_write(&af_ops_sem);
-	rcu_read_lock();
-	list_for_each_entry_rcu(af_ops, &rtnl_af_ops, list) {
+	down_read(&af_ops_sem);
+	list_for_each_entry(af_ops, &rtnl_af_ops, list) {
-	rcu_read_unlock();
+	up_read(&af_ops_sem);
-	list_for_each_entry_rcu(af_ops, &rtnl_af_ops, list) {
+	list_for_each_entry(af_ops, &rtnl_af_ops, list) {
-	rcu_read_lock();
+	down_read(&af_ops_sem);
-		goto nla_put_failure_rcu;
-	rcu_read_unlock();
+		goto nla_put_failure_sem;
+	up_read(&af_ops_sem);
-nla_put_failure_rcu:
-	rcu_read_unlock();
+nla_put_failure_sem:
+	up_read(&af_ops_sem);
-			rcu_read_lock();
+			down_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
-					rcu_read_unlock();
+					up_read(&af_ops_sem);
-			rcu_read_unlock();
+			up_read(&af_ops_sem);
-			rcu_read_lock();
-
+			down_read(&af_ops_sem);
-				rcu_read_unlock();
+				up_read(&af_ops_sem);
... (truncated)
```

## Section 6
- **Source**: https://github.com/congwang/linux/commit/be8f66215e3e2e8263470101f5ad0b0d04a4f96f

### Commit Message
```
[PATCH] netfilter: arptables: use pernet ops struct during unregister

Like with iptables and ebtables, hook unregistration has to use the
pernet ops struct, not the template.

This triggered following splat:
  hook not found, pf 3 num 0
  WARNING: CPU: 0 PID: 224 at net/netfilter/core.c:480 __nf_unregister_net_hook+0x1eb/0x610 net/netfilter/core.c:480
[..]
 nf_unregister_net_hook net/netfilter/core.c:502 [inline]
 nf_unregister_net_hooks+0x117/0x160 net/netfilter/core.c:576
 arpt_unregister_table_pre_exit+0x67/0x80 net/ipv4/netfilter/arp_tables.c:1565

Fixes: f9006acc8dfe5 ("netfilter: arp_tables: pass table pointer via nf_hook_ops")
Reported-by: syzbot+dcccba8a1e41a38cb9df@syzkaller.appspotmail.com
Signed-off-by: Florian Westphal <fw@strlen.de>
Signed-off-by: Pablo Neira Ayuso <pablo@netfilter.org>
(cherry picked from commit 43016d02cf6e46edfc4696452251d34bba0c0435)
---
 include/linux/netfilter_arp/arp_tables.h | 3 +--
 net/ipv4/netfilter/arp_tables.c          | 5 ++---
 net/ipv4/netfilter/arptable_filter.c     | 2 +-
 3 files changed, 4 insertions(+), 6 deletions(-)
```

### File: `include/linux/netfilter_arp/arp_tables.h`

**Changed lines:**
```diff
-void arpt_unregister_table_pre_exit(struct net *net, const char *name,
-				    const struct nf_hook_ops *ops);
+void arpt_unregister_table_pre_exit(struct net *net, const char *name);
```

### File: `net/ipv4/netfilter/arp_tables.c`

**Changed lines:**
```diff
-void arpt_unregister_table_pre_exit(struct net *net, const char *name,
-				    const struct nf_hook_ops *ops)
+void arpt_unregister_table_pre_exit(struct net *net, const char *name)
-		nf_unregister_net_hooks(net, ops, hweight32(table->valid_hooks));
+		nf_unregister_net_hooks(net, table->ops, hweight32(table->valid_hooks));
```

### File: `net/ipv4/netfilter/arptable_filter.c`

**Changed lines:**
```diff
-	arpt_unregister_table_pre_exit(net, "filter", arpfilter_ops);
+	arpt_unregister_table_pre_exit(net, "filter");
```
