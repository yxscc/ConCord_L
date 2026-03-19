# Patch Context: SYZBOT-b42fe626038981fb

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3aba70aed91f2b283f7952be152ad76ec5c34975

### Commit Message
```
[PATCH 1/3] MAINTAINERS: gpio-regmap: make myself a maintainer of it

When I've upstreamed the gpio-regmap driver, I didn't have that much
experience with kernel maintenance, so I've just added myself as a
reviewer. I've gained quite some experience, so I'd like to step up
as a maintainer for it.

Signed-off-by: Michael Walle <michael@walle.cc>
Acked-by: Linus Walleij <linus.walleij@linaro.org>
Signed-off-by: Bartosz Golaszewski <bartosz.golaszewski@linaro.org>
---
 MAINTAINERS | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-R:	Michael Walle <michael@walle.cc>
+M:	Michael Walle <michael@walle.cc>
```

### File: `drivers/gpio/gpio-tb10x.c`

**Changed lines:**
```diff
-			return ret;
+			goto err_remove_domain;
+
+err_remove_domain:
+	irq_domain_remove(tb10x_gpio->domain);
+	return ret;
```

### File: `drivers/gpio/gpio-sim.c`

**Changed lines:**
```diff
+#include <linux/minmax.h>
-static char **gpio_sim_make_line_names(struct gpio_sim_bank *bank,
-				       unsigned int *line_names_size)
+static unsigned int gpio_sim_get_line_names_size(struct gpio_sim_bank *bank)
-	unsigned int max_offset = 0;
-	bool has_line_names = false;
-	char **line_names;
+	unsigned int size = 0;
-		if (line->offset >= bank->num_lines)
+		if (!line->name || (line->offset >= bank->num_lines))
-		if (line->name) {
-			if (line->offset > max_offset)
-				max_offset = line->offset;
-
-			/*
-			 * max_offset can stay at 0 so it's not an indicator
-			 * of whether line names were configured at all.
-			 */
-			has_line_names = true;
-		}
+		size = max(size, line->offset + 1);
-	if (!has_line_names)
-		/*
-		 * This is not an error - NULL means, there are no line
-		 * names configured.
-		 */
-		return NULL;
-
-	*line_names_size = max_offset + 1;
+	return size;
+}
-	line_names = kcalloc(*line_names_size, sizeof(*line_names), GFP_KERNEL);
-	if (!line_names)
-		return ERR_PTR(-ENOMEM);
+static void
+gpio_sim_set_line_names(struct gpio_sim_bank *bank, char **line_names)
+{
+	struct gpio_sim_line *line;
-		if (line->offset >= bank->num_lines)
+		if (!line->name || (line->offset >= bank->num_lines))
-		if (line->name && (line->offset <= max_offset))
-			line_names[line->offset] = line->name;
+		line_names[line->offset] = line->name;
-
-	return line_names;
-	unsigned int prop_idx = 0, line_names_size = 0;
+	unsigned int prop_idx = 0, line_names_size;
-	line_names = gpio_sim_make_line_names(bank, &line_names_size);
-	if (IS_ERR(line_names))
-		return ERR_CAST(line_names);
... (truncated)
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e044374a8a0a99e46f4e6d6751d3042b6d9cc12e

### Commit Message
```
[PATCH] ima: annotate iint mutex to avoid lockdep false positive
 warnings

It is not clear that IMA should be nested at all, but as long is it
measures files both on overlayfs and on underlying fs, we need to
annotate the iint mutex to avoid lockdep false positives related to
IMA + overlayfs, same as overlayfs annotates the inode mutex.

Reported-and-tested-by: syzbot+b42fe626038981fb7bfa@syzkaller.appspotmail.com
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
Cc: stable@vger.kernel.org
Signed-off-by: Mimi Zohar <zohar@linux.ibm.com>
---
 security/integrity/iint.c | 48 ++++++++++++++++++++++++++++++---------
 1 file changed, 37 insertions(+), 11 deletions(-)
```

### File: `security/integrity/iint.c`

**Changed lines:**
```diff
-static void iint_free(struct integrity_iint_cache *iint)
+#define IMA_MAX_NESTING (FILESYSTEM_MAX_STACK_DEPTH+1)
+
+/*
+ * It is not clear that IMA should be nested at all, but as long is it measures
+ * files both on overlayfs and on underlying fs, we need to annotate the iint
+ * mutex to avoid lockdep false positives related to IMA + overlayfs.
+ * See ovl_lockdep_annotate_inode_mutex_key() for more details.
+ */
+static inline void iint_lockdep_annotate(struct integrity_iint_cache *iint,
+					 struct inode *inode)
+{
+#ifdef CONFIG_LOCKDEP
+	static struct lock_class_key iint_mutex_key[IMA_MAX_NESTING];
+
+	int depth = inode->i_sb->s_stack_depth;
+
+	if (WARN_ON_ONCE(depth < 0 || depth >= IMA_MAX_NESTING))
+		depth = 0;
+
+	lockdep_set_class(&iint->mutex, &iint_mutex_key[depth]);
+#endif
+}
+
+static void iint_init_always(struct integrity_iint_cache *iint,
+			     struct inode *inode)
-	kfree(iint->ima_hash);
+	mutex_init(&iint->mutex);
+	iint_lockdep_annotate(iint, inode);
+}
+
+static void iint_free(struct integrity_iint_cache *iint)
+{
+	kfree(iint->ima_hash);
+	mutex_destroy(&iint->mutex);
+	iint_init_always(iint, inode);
+
-static void init_once(void *foo)
+static void iint_init_once(void *foo)
-	iint->ima_file_status = INTEGRITY_UNKNOWN;
-	iint->ima_mmap_status = INTEGRITY_UNKNOWN;
-	iint->ima_bprm_status = INTEGRITY_UNKNOWN;
-	iint->ima_read_status = INTEGRITY_UNKNOWN;
-	iint->ima_creds_status = INTEGRITY_UNKNOWN;
-	iint->evm_status = INTEGRITY_UNKNOWN;
-	mutex_init(&iint->mutex);
-			      0, SLAB_PANIC, init_once);
+			      0, SLAB_PANIC, iint_init_once);
```

## Section 3
- **Source**: https://github.com/amir73il/linux/commit/79be50b1a644f0782b0b914e1cbcb603d16c3f4b

### Commit Message
```
[PATCH] ima: annotate iint mutex to avoid lockdep false positive
 warnings

It is not clear that IMA should be nested at all, but as long is it
measures files both on overlayfs and on underlying fs, we need to
annotate the iint mutex to avoid lockdep false positives related to
IMA + overlayfs, same as overlayfs annotates the inode mutex.

Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 security/integrity/iint.c | 48 ++++++++++++++++++++++++++++++---------
 1 file changed, 37 insertions(+), 11 deletions(-)
```

### File: `security/integrity/iint.c`

**Changed lines:**
```diff
-static void iint_free(struct integrity_iint_cache *iint)
+#define IMA_MAX_NESTING FILESYSTEM_MAX_STACK_DEPTH
+
+/*
+ * It is not clear that IMA should be nested at all, but as long is it measures
+ * files both on overlayfs and on underlying fs, we need to annotate the iint
+ * mutex to avoid lockdep false positives related to IMA + overlayfs.
+ * See ovl_lockdep_annotate_inode_mutex_key() for more details.
+ */
+static inline void iint_lockdep_annotate(struct integrity_iint_cache *iint,
+					 struct inode *inode)
+{
+#ifdef CONFIG_LOCKDEP
+	static struct lock_class_key iint_mutex_key[IMA_MAX_NESTING];
+
+	int depth = inode->i_sb->s_stack_depth - 1;
+
+	if (WARN_ON_ONCE(depth < 0 || depth >= IMA_MAX_NESTING))
+		depth = 0;
+
+	lockdep_set_class(&iint->mutex, &iint_mutex_key[depth]);
+#endif
+}
+
+static void iint_init_always(struct integrity_iint_cache *iint,
+			     struct inode *inode)
-	kfree(iint->ima_hash);
+	mutex_init(&iint->mutex);
+	iint_lockdep_annotate(iint, inode);
+}
+
+static void iint_free(struct integrity_iint_cache *iint)
+{
+	kfree(iint->ima_hash);
+	mutex_destroy(&iint->mutex);
+	iint_init_always(iint, inode);
+
-static void init_once(void *foo)
+static void iint_init_once(void *foo)
-	iint->ima_file_status = INTEGRITY_UNKNOWN;
-	iint->ima_mmap_status = INTEGRITY_UNKNOWN;
-	iint->ima_bprm_status = INTEGRITY_UNKNOWN;
-	iint->ima_read_status = INTEGRITY_UNKNOWN;
-	iint->ima_creds_status = INTEGRITY_UNKNOWN;
-	iint->evm_status = INTEGRITY_UNKNOWN;
-	mutex_init(&iint->mutex);
-			      0, SLAB_PANIC, init_once);
+			      0, SLAB_PANIC, iint_init_once);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=089866061428ec9bf67221247c936792078c41a4

### Commit Message
```
[PATCH] nvdimm: Fix badblocks clear off-by-one error

nvdimm_clear_badblocks_region() validates badblock clearing requests
against the span of the region, however it compares the inclusive
badblock request range to the exclusive region range. Fix up the
off-by-one error.

Fixes: 23f498448362 ("libnvdimm: rework region badblocks clearing")
Cc: <stable@vger.kernel.org>
Signed-off-by: Chris Ye <chris.ye@intel.com>
Reviewed-by: Vishal Verma <vishal.l.verma@intel.com>
Link: https://lore.kernel.org/r/165404219489.2445897.9792886413715690399.stgit@dwillia2-xfh
Signed-off-by: Dan Williams <dan.j.williams@intel.com>
---
 drivers/nvdimm/bus.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `drivers/nvdimm/bus.c`

**Changed lines:**
```diff
-	if (ctx->phys < nd_region->ndr_start
-			|| (ctx->phys + ctx->cleared) > ndr_end)
+	if (ctx->phys < nd_region->ndr_start ||
+	    (ctx->phys + ctx->cleared - 1) > ndr_end)
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=708fa01597fa002599756bf56a96d0de1677375c

### Commit Message
```
[PATCH] ovl: allow upperdir inside lowerdir

Commit 146d62e5a586 ("ovl: detect overlapping layers") made sure we don't
have overlapping layers, but it also broke the arguably valid use case of

 mount -olowerdir=/,upperdir=/subdir,..

where upperdir overlaps lowerdir on the same filesystem.  This has been
causing regressions.

Revert the check, but only for the specific case where upperdir and/or
workdir are subdirectories of lowerdir.  Any other overlap (e.g. lowerdir
is subdirectory of upperdir, etc) case is crazy, so leave the check in
place for those.

Overlaps are detected at lookup time too, so reverting the mount time check
should be safe.

Fixes: 146d62e5a586 ("ovl: detect overlapping layers")
Cc: <stable@vger.kernel.org> # v5.2
Signed-off-by: Miklos Szeredi <mszeredi@redhat.com>
---
 fs/overlayfs/super.c | 12 +++++++-----
 1 file changed, 7 insertions(+), 5 deletions(-)
```

### File: `fs/overlayfs/super.c`

**Changed lines:**
```diff
-			   struct dentry *dentry, const char *name)
+			   struct dentry *dentry, const char *name,
+			   bool is_lower)
-		if (ovl_lookup_trap_inode(sb, parent)) {
+		if (is_lower && ovl_lookup_trap_inode(sb, parent)) {
-				      "upperdir");
+				      "upperdir", false);
-		err = ovl_check_layer(sb, ofs, ofs->workbasedir, "workdir");
+		err = ovl_check_layer(sb, ofs, ofs->workbasedir, "workdir",
+				      false);
-				      "lowerdir");
+				      "lowerdir", true);
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9fdfb15a3dbf818e06be514f4abbfc071004cbe7

### Commit Message
```
[PATCH 01/37] net: ipv4: fix one memleak in __inet_del_ifa()

I got the below warning when do fuzzing test:
unregister_netdevice: waiting for bond0 to become free. Usage count = 2

It can be repoduced via:

ip link add bond0 type bond
sysctl -w net.ipv4.conf.bond0.promote_secondaries=1
ip addr add 4.117.174.103/0 scope 0x40 dev bond0
ip addr add 192.168.100.111/255.255.255.254 scope 0 dev bond0
ip addr add 0.0.0.4/0 scope 0x40 secondary dev bond0
ip addr del 4.117.174.103/0 scope 0x40 dev bond0
ip link delete bond0 type bond

In this reproduction test case, an incorrect 'last_prim' is found in
__inet_del_ifa(), as a result, the secondary address(0.0.0.4/0 scope 0x40)
is lost. The memory of the secondary address is leaked and the reference of
in_device and net_device is leaked.

Fix this problem:
Look for 'last_prim' starting at location of the deleted IP and inserting
the promoted IP into the location of 'last_prim'.

Fixes: 0ff60a45678e ("[IPV4]: Fix secondary IP addresses after promotion")
Signed-off-by: Liu Jian <liujian56@huawei.com>
Signed-off-by: Julian Anastasov <ja@ssi.bg>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/ipv4/devinet.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `net/ipv4/devinet.c`

**Changed lines:**
```diff
-	struct in_ifaddr *last_prim;
+	struct in_ifaddr __rcu **last_prim;
-	last_prim = rtnl_dereference(in_dev->ifa_list);
+	last_prim = ifap;
-				last_prim = ifa;
+				last_prim = &ifa->ifa_next;
-			last_sec = rtnl_dereference(last_prim->ifa_next);
+			last_sec = rtnl_dereference(*last_prim);
-			rcu_assign_pointer(last_prim->ifa_next, promote);
+			rcu_assign_pointer(*last_prim, promote);
```

### File: `tools/testing/selftests/net/bind_bhash.sh`

**Changed lines:**
```diff
-SAVED_NR_FILES=$(ulimit -n)
+readonly NETNS="ns-$(mktemp -u XXXXXX)"
+    ip netns add "${NETNS}"
+    ip -netns "${NETNS}" link add veth0 type veth peer name veth1
+    ip -netns "${NETNS}" link set lo up
+    ip -netns "${NETNS}" link set veth0 up
+    ip -netns "${NETNS}" link set veth1 up
+
-	ip addr add $addr_v6 nodad dev eth0
+        ip -netns "${NETNS}" addr add $addr_v6 nodad dev veth0
-	ip addr add $addr_v4 dev lo
+        ip -netns "${NETNS}" addr add $addr_v4 dev lo
-	ulimit -n $NR_FILES
-    if [[ "$use_v6" == true ]]; then
-	ip addr del $addr_v6 dev eth0
-    else
-	ip addr del $addr_v4/32 dev lo
-    fi
-    ulimit -n $SAVED_NR_FILES
+    ip netns del "${NETNS}"
-    ./bind_bhash $port "ipv6" $addr_v6
+    ip netns exec "${NETNS}" sh -c \
+        "ulimit -n ${NR_FILES};./bind_bhash ${port} ipv6 ${addr_v6}"
-    ./bind_bhash $port "ipv4" $addr_v4
+    ip netns exec "${NETNS}" sh -c \
+        "ulimit -n ${NR_FILES};./bind_bhash ${port} ipv4 ${addr_v4}"
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.c`

**Changed lines:**
```diff
+			of_node_put(intf_node);
```

### File: `drivers/net/ethernet/microchip/vcap/vcap_api.c`

**Changed lines:**
```diff
-			return ERR_PTR(-ENOMEM);
+			goto err;
-			return ERR_PTR(-ENOMEM);
+			goto err;
+
+err:
+	list_for_each_entry_safe(ckf, newckf, &duprule->data.keyfields, ctrl.list) {
+		list_del(&ckf->ctrl.list);
+		kfree(ckf);
+	}
+
+	list_for_each_entry_safe(caf, newcaf, &duprule->data.actionfields, ctrl.list) {
+		list_del(&caf->ctrl.list);
+		kfree(caf);
+	}
+
+	kfree(duprule);
+	return ERR_PTR(-ENOMEM);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/cn10k.c`

**Changed lines:**
```diff
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+	int cnt = cq->pool_ptrs;
-	int num_ptrs = 1;
+	int num_ptrs = 1;
+	return cnt - cq->pool_ptrs;
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/cn10k.h`

**Changed lines:**
```diff
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.c`

**Changed lines:**
```diff
-	if (unlikely(__otx2_alloc_rbuf(pfvf, cq->rbpool, dma))) {
-		struct refill_work *work;
-		struct delayed_work *dwork;
-
-		work = &pfvf->refill_wrk[cq->cq_idx];
-		dwork = &work->pool_refill_work;
-		/* Schedule a task if no other task is running */
-		if (!cq->refill_task_sched) {
-			cq->refill_task_sched = true;
-			schedule_delayed_work(dwork,
-					      msecs_to_jiffies(100));
-		}
+	if (unlikely(__otx2_alloc_rbuf(pfvf, cq->rbpool, dma)))
-	}
-	struct otx2_pool *rbpool;
-	int qidx, free_ptrs = 0;
-	dma_addr_t bufptr;
+	int qidx;
-	rbpool = cq->rbpool;
-	free_ptrs = cq->pool_ptrs;
-	while (cq->pool_ptrs) {
-		if (otx2_alloc_rbuf(pfvf, rbpool, &bufptr)) {
-			/* Schedule a WQ if we fails to free atleast half of the
-			 * pointers else enable napi for this RQ.
-			 */
-			if (!((free_ptrs - cq->pool_ptrs) > free_ptrs / 2)) {
-				struct delayed_work *dwork;
-
-				dwork = &wrk->pool_refill_work;
-				schedule_delayed_work(dwork,
-						      msecs_to_jiffies(100));
-			} else {
-				cq->refill_task_sched = false;
-			}
-			return;
-		}
-		pfvf->hw_ops->aura_freeptr(pfvf, qidx, bufptr + OTX2_HEAD_ROOM);
-		cq->pool_ptrs--;
-	}
+
+	local_bh_disable();
+	napi_schedule(wrk->napi);
+	local_bh_enable();
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.h`

**Changed lines:**
```diff
+	struct napi_struct *napi;
-	void	(*refill_pool_ptrs)(void *dev, struct otx2_cq_queue *cq);
+	int	(*refill_pool_ptrs)(void *dev, struct otx2_cq_queue *cq);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_pf.c`

**Changed lines:**
```diff
+	for (wrk = 0; wrk < pf->qset.cq_cnt; wrk++)
+		cancel_delayed_work_sync(&pf->refill_wrk[wrk].pool_refill_work);
+	devm_kfree(pf->dev, pf->refill_wrk);
+
-	for (wrk = 0; wrk < pf->qset.cq_cnt; wrk++)
-		cancel_delayed_work_sync(&pf->refill_wrk[wrk].pool_refill_work);
-	devm_kfree(pf->dev, pf->refill_wrk);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_txrx.c`

**Changed lines:**
```diff
-void otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+int otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+	int cnt = cq->pool_ptrs;
+
+	return cnt - cq->pool_ptrs;
+	int filled_cnt = -1;
-		pfvf->hw_ops->refill_pool_ptrs(pfvf, rx_cq);
+		filled_cnt = pfvf->hw_ops->refill_pool_ptrs(pfvf, rx_cq);
-		/* Re-enable interrupts */
-		otx2_write64(pfvf, NIX_LF_CINTX_ENA_W1S(cq_poll->cint_idx),
-			     BIT_ULL(0));
+		if (unlikely(!filled_cnt)) {
+			struct refill_work *work;
+			struct delayed_work *dwork;
+
+			work = &pfvf->refill_wrk[cq->cq_idx];
+			dwork = &work->pool_refill_work;
+			/* Schedule a task if no other task is running */
+			if (!cq->refill_task_sched) {
+				work->napi = napi;
+				cq->refill_task_sched = true;
+				schedule_delayed_work(dwork,
+						      msecs_to_jiffies(100));
+			}
+		} else {
+			/* Re-enable interrupts */
+			otx2_write64(pfvf,
+				     NIX_LF_CINTX_ENA_W1S(cq_poll->cint_idx),
+				     BIT_ULL(0));
+		}
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_txrx.h`

**Changed lines:**
```diff
-void otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
```

### File: `net/smc/smc_stats.h`

**Changed lines:**
```diff
-	bool is_v2 = (i->smcd_version & SMC_V2); \
+	u8 version = is_smcd ? i->smcd_version : i->smcr_version; \
+	bool is_v2 = (version & SMC_V2); \
```

### File: `net/smc/smc_core.c`

**Changed lines:**
```diff
+	spin_lock_bh(&smc_lgr_list.lock);
+	spin_unlock_bh(&smc_lgr_list.lock);
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
-		hrtimer_start(&tx_q->txtimer,
-			      STMMAC_COAL_TIMER(priv->tx_coal_timer[queue]),
-			      HRTIMER_MODE_REL);
+		stmmac_tx_timer_arm(priv, queue);
+	u32 tx_coal_timer = priv->tx_coal_timer[queue];
+
+	if (!tx_coal_timer)
+		return;
-		      STMMAC_COAL_TIMER(priv->tx_coal_timer[queue]),
+		      STMMAC_COAL_TIMER(tx_coal_timer),
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.c`

**Changed lines:**
```diff
-void bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
-				   u32 *rule_cnt)
+int bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
+				  u32 *rule_cnt)
+		if (j == *rule_cnt)
+			return -EMSGSIZE;
+
+
+	return 0;
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.h`

**Changed lines:**
```diff
-void bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
-				   u32 *rule_cnt);
+int bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
+				  u32 *rule_cnt);
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp_ethtool.c`

**Changed lines:**
```diff
-		bcmasp_netfilt_get_all_active(intf, rule_locs, &cmd->rule_cnt);
+		err = bcmasp_netfilt_get_all_active(intf, rule_locs, &cmd->rule_cnt);
```

### File: `drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c`

**Changed lines:**
```diff
+			if (loc == info->rule_cnt) {
+				ret = -EMSGSIZE;
+				break;
+			}
+
```

### File: `drivers/net/ethernet/mediatek/mtk_eth_soc.c`

**Changed lines:**
```diff
+		if (cnt == cmd->rule_cnt)
+			return -EMSGSIZE;
+
```

### File: `net/hsr/hsr_forward.c`

**Changed lines:**
```diff
+		return -EINVAL;
```

### File: `drivers/net/ethernet/adi/adin1110.c`

**Changed lines:**
```diff
-	port_rules = adin1110_port_rules(port_priv, false, true);
+	port_rules = adin1110_port_rules(other_port, false, true);
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
-		/* We need to hide the FDB entry for unknown multicast */
-		if (l2_lookup.macaddr == SJA1105_UNKNOWN_MULTICAST &&
-		    l2_lookup.mask_macaddr == SJA1105_UNKNOWN_MULTICAST)
-			continue;
-
+		/* Hardware FDB is shared for fdb and mdb, "bridge fdb show"
+		 * only wants to see unicast
+		 */
+		if (is_multicast_ether_addr(macaddr))
+			continue;
+
-ETIMEDOUT, because it just looks at the read_poll_timeout() return code.
```

### File: `drivers/net/dsa/sja1105/sja1105_dynamic_config.c`

**Changed lines:**
```diff
-	int rc;
-
-	return read_poll_timeout(sja1105_dynamic_config_poll_valid,
-				 rc, rc != -EAGAIN,
-				 SJA1105_DYNAMIC_CONFIG_SLEEP_US,
-				 SJA1105_DYNAMIC_CONFIG_TIMEOUT_US,
-				 false, priv, cmd, ops);
+	int err, rc;
+
+	err = read_poll_timeout(sja1105_dynamic_config_poll_valid,
+				rc, rc != -EAGAIN,
+				SJA1105_DYNAMIC_CONFIG_SLEEP_US,
+				SJA1105_DYNAMIC_CONFIG_TIMEOUT_US,
+				false, priv, cmd, ops);
+	return err < 0 ? err : rc;
```

### File: `drivers/net/dsa/sja1105/sja1105_dynamic_config.c`

**Changed lines:**
```diff
-				  struct sja1105_dyn_cmd *cmd,
-				  const struct sja1105_dynamic_table_ops *ops)
+				  const struct sja1105_dynamic_table_ops *ops,
+				  void *entry, bool check_valident,
+				  bool check_errors)
+	struct sja1105_dyn_cmd cmd = {};
-	/* We don't _need_ to read the full entry, just the command area which
-	 * is a fixed SJA1105_SIZE_DYN_CMD. But our cmd_packing() API expects a
-	 * buffer that contains the full entry too. Additionally, our API
-	 * doesn't really know how many bytes into the buffer does the command
-	 * area really begin. So just read back the whole entry.
-	 */
+	/* Read back the whole entry + command structure. */
-	memset(cmd, 0, sizeof(*cmd));
-	ops->cmd_packing(packed_buf, cmd, UNPACK);
+	ops->cmd_packing(packed_buf, &cmd, UNPACK);
-	return cmd->valid ? -EAGAIN : 0;
+	if (cmd.valid)
+		return -EAGAIN;
+
+	if (check_valident && !cmd.valident && !(ops->access & OP_VALID_ANYWAY))
+		return -ENOENT;
+
+	if (check_errors && cmd.errors)
+		return -EINVAL;
+
+	/* Don't dereference possibly NULL pointer - maybe caller
+	 * only wanted to see whether the entry existed or not.
+	 */
+	if (entry)
+		ops->entry_packing(packed_buf, entry, UNPACK);
+
+	return 0;
-				     struct sja1105_dyn_cmd *cmd,
-				     const struct sja1105_dynamic_table_ops *ops)
+				     const struct sja1105_dynamic_table_ops *ops,
+				     void *entry, bool check_valident,
+				     bool check_errors)
-				false, priv, cmd, ops);
+				false, priv, ops, entry, check_valident,
+				check_errors);
-	if (rc < 0) {
-		mutex_unlock(&priv->dynamic_config_lock);
-		return rc;
-	}
-
-	rc = sja1105_dynamic_config_wait_complete(priv, &cmd, ops);
-	mutex_unlock(&priv->dynamic_config_lock);
-		return rc;
+		goto out;
... (truncated)
```

### File: `drivers/net/dsa/sja1105/sja1105.h`

**Changed lines:**
```diff
+	/* Serializes accesses to the FDB */
+	struct mutex fdb_lock;
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
+	int rc;
-	return priv->info->fdb_add_cmd(ds, port, addr, vid);
+	mutex_lock(&priv->fdb_lock);
+	rc = priv->info->fdb_add_cmd(ds, port, addr, vid);
+	mutex_unlock(&priv->fdb_lock);
+
+	return rc;
-static int sja1105_fdb_del(struct dsa_switch *ds, int port,
-			   const unsigned char *addr, u16 vid,
-			   struct dsa_db db)
+static int __sja1105_fdb_del(struct dsa_switch *ds, int port,
+			     const unsigned char *addr, u16 vid,
+			     struct dsa_db db)
+static int sja1105_fdb_del(struct dsa_switch *ds, int port,
+			   const unsigned char *addr, u16 vid,
+			   struct dsa_db db)
+{
+	struct sja1105_private *priv = ds->priv;
+	int rc;
+
+	mutex_lock(&priv->fdb_lock);
+	rc = __sja1105_fdb_del(ds, port, addr, vid, db);
+	mutex_unlock(&priv->fdb_lock);
+
+	return rc;
+}
+
+	mutex_lock(&priv->fdb_lock);
+
-			return;
+			break;
-		rc = sja1105_fdb_del(ds, port, macaddr, l2_lookup.vlanid, db);
+		rc = __sja1105_fdb_del(ds, port, macaddr, l2_lookup.vlanid, db);
-			return;
+			break;
+
+	mutex_unlock(&priv->fdb_lock);
-	int match;
+	int match, rc;
+
+	mutex_lock(&priv->fdb_lock);
-		return -ENOSPC;
+		rc = -ENOSPC;
+		goto out;
-	return sja1105_dynamic_config_write(priv, BLK_IDX_L2_LOOKUP,
-					    l2_lookup[match].index,
-					    &l2_lookup[match],
-					    true);
+	rc = sja1105_dynamic_config_write(priv, BLK_IDX_L2_LOOKUP,
+					  l2_lookup[match].index,
... (truncated)
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
+	mutex_lock(&priv->fdb_lock);
+	mutex_unlock(&priv->fdb_lock);
```

### File: `drivers/net/usb/r8152.c`

**Changed lines:**
```diff
+	if (!budget)
+		return 0;
+
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
+	else if (copied)
+		kcm_tx_msg(head)->last_skb = skb;
```

### File: `drivers/net/ethernet/mediatek/mtk_eth_soc.c`

**Changed lines:**
```diff
+	dma_addr_t dma_addr = DMA_MAPPING_ERROR;
-		dma_addr_t dma_addr;
-		if (MTK_HAS_CAPS(eth->soc->caps, MTK_36BIT_DMA))
+		if (MTK_HAS_CAPS(eth->soc->caps, MTK_36BIT_DMA) &&
+		    likely(dma_addr != DMA_MAPPING_ERROR))
```

### File: `drivers/net/ethernet/mediatek/mtk_ppe_offload.c`

**Changed lines:**
```diff
-		pse_port = 1;
+		pse_port = PSE_GDM1_PORT;
-		pse_port = 2;
+		pse_port = PSE_GDM2_PORT;
+	else if (dev == eth->netdev[2])
+		pse_port = PSE_GDM3_PORT;
-EINPROGRESS and sk->sk_err is set to EBADMSG due to rec_seq overflow,
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-		if (err && sk->sk_err == EBADMSG) {
+		if (err && err != -EINPROGRESS && sk->sk_err == EBADMSG) {
-		if (err && sk->sk_err == EBADMSG) {
+		if (err && err != -EINPROGRESS && sk->sk_err == EBADMSG) {
```

### File: `drivers/net/ethernet/cadence/macb_main.c`

**Changed lines:**
```diff
-		macb_set_tx_clk(bp, speed);
-
+	if (!(bp->caps & MACB_CAPS_MACB_IS_EMAC))
+		macb_set_tx_clk(bp, speed);
+
```

### File: `drivers/net/veth.c`

**Changed lines:**
```diff
+	veth_set_xdp_features(dev);
+
```

### File: `include/net/ipv6.h`

**Changed lines:**
```diff
-static inline int ip6_sock_set_addr_preferences(struct sock *sk, bool val)
+static inline int ip6_sock_set_addr_preferences(struct sock *sk, int val)
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
+	if (!net_eq(ib2_net(tb), net) || tb->port != port ||
+	    tb->l3mdev != l3mdev)
+		return false;
+
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev &&
-			ipv6_addr_equal(&tb->v6_rcv_saddr, &sk->sk_v6_rcv_saddr);
-	else
+		return ipv6_addr_equal(&tb->v6_rcv_saddr, &sk->sk_v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev && tb->rcv_saddr == sk->sk_rcv_saddr;
+	return tb->rcv_saddr == sk->sk_rcv_saddr;
+	if (!net_eq(ib2_net(tb), net) || tb->port != port ||
+	    tb->l3mdev != l3mdev)
+		return false;
+
-			return net_eq(ib2_net(tb), net) && tb->port == port &&
-				tb->l3mdev == l3mdev &&
-				ipv6_addr_any(&tb->v6_rcv_saddr);
+			return ipv6_addr_any(&tb->v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev &&
-			ipv6_addr_any(&tb->v6_rcv_saddr);
-	else
+		return ipv6_addr_any(&tb->v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev && tb->rcv_saddr == 0;
+	return tb->rcv_saddr == 0;
```

### File: `include/net/ipv6.h`

**Changed lines:**
```diff
+static inline bool ipv6_addr_v4mapped_any(const struct in6_addr *a)
+{
+	return ipv6_addr_v4mapped(a) && ipv4_is_zeronet(a->s6_addr32[3]);
+}
+
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
-			return ipv6_addr_any(&tb->v6_rcv_saddr);
+			return ipv6_addr_any(&tb->v6_rcv_saddr) ||
+				ipv6_addr_v4mapped_any(&tb->v6_rcv_saddr);
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
-	if (sk->sk_family != tb->family)
+	if (sk->sk_family != tb->family) {
+		if (sk->sk_family == AF_INET)
+			return ipv6_addr_v4mapped(&tb->v6_rcv_saddr) &&
+				tb->v6_rcv_saddr.s6_addr32[3] == sk->sk_rcv_saddr;
+
+	}
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
-		     (struct sockaddr *)&self->addr4, sizeof(self->addr6),
+		     (struct sockaddr *)&self->addr4, sizeof(self->addr4),
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
-	int expected_errno;
+	int expected_errno;
+	.expected_errno = EADDRINUSE,
+	.expected_errno = 0,
+	.expected_errno = EADDRINUSE,
+	.expected_errno = 0,
-
-	if (variant->addr6_const == &in6addr_any)
-		self->expected_errno = EADDRINUSE;
-	else
-		self->expected_errno = 0;
+		  int expected_errno,
-	if (self->expected_errno) {
+	if (expected_errno) {
-		ASSERT_EQ(errno, self->expected_errno);
+		ASSERT_EQ(errno, expected_errno);
-	bind_sockets(_metadata, self,
+	bind_sockets(_metadata, self, variant->expected_errno,
-	bind_sockets(_metadata, self,
+	bind_sockets(_metadata, self, variant->expected_errno,
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
+struct in6_addr in6addr_v4mapped_any = {
+	.s6_addr = {
+		0, 0, 0, 0,
+		0, 0, 0, 0,
+		0, 0, 255, 255,
+		0, 0, 0, 0
+	}
+};
+
+struct in6_addr in6addr_v4mapped_loopback = {
+	.s6_addr = {
+		0, 0, 0, 0,
+		0, 0, 0, 0,
+		0, 0, 255, 255,
+		127, 0, 0, 1
+	}
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_any_v6_v4mapped_any)
+{
+	.addr4_const = INADDR_ANY,
+	.addr6_const = &in6addr_v4mapped_any,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_any_v6_v4mapped_local)
+{
+	.addr4_const = INADDR_ANY,
+	.addr6_const = &in6addr_v4mapped_loopback,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_local_v6_v4mapped_any)
+{
+	.addr4_const = INADDR_LOOPBACK,
+	.addr6_const = &in6addr_v4mapped_any,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_local_v6_v4mapped_local)
+{
+	.addr4_const = INADDR_LOOPBACK,
+	.addr6_const = &in6addr_v4mapped_loopback,
+	.expected_errno = EADDRINUSE,
+};
+
```

### File: `drivers/net/ethernet/intel/ixgbe/ixgbe_ptp.c`

**Changed lines:**
```diff
+	u32 aflags = adapter->flags;
-		adapter->flags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-			adapter->flags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
+			aflags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
-		adapter->flags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
-		adapter->flags &= ~IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER;
+		aflags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
+		aflags &= ~IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER;
+	/* configure adapter flags only when HW is actually configured */
+	adapter->flags = aflags;
+
```

### File: `drivers/net/ethernet/intel/igb/igb_main.c`

**Changed lines:**
```diff
-	if (!old_vfs)
+	if (!old_vfs) {
+		if (err)
+			goto err_out;
+	}
```

### File: `drivers/net/ethernet/renesas/rswitch.c`

**Changed lines:**
```diff
-	napi_complete(napi);
-
-	rswitch_enadis_data_irq(priv, rdev->tx_queue->index, true);
-	rswitch_enadis_data_irq(priv, rdev->rx_queue->index, true);
+	if (napi_complete_done(napi, budget - quota)) {
+		rswitch_enadis_data_irq(priv, rdev->tx_queue->index, true);
+		rswitch_enadis_data_irq(priv, rdev->rx_queue->index, true);
+	}
```

### File: `drivers/net/ethernet/renesas/rswitch.c`

**Changed lines:**
```diff
+	unsigned long flags;
+		spin_lock_irqsave(&priv->lock, flags);
+		spin_unlock_irqrestore(&priv->lock, flags);
+		spin_lock(&rdev->priv->lock);
+		spin_unlock(&rdev->priv->lock);
+	unsigned long flags;
+	spin_lock_irqsave(&rdev->priv->lock, flags);
+	spin_unlock_irqrestore(&rdev->priv->lock, flags);
+	unsigned long flags;
+	spin_lock_irqsave(&rdev->priv->lock, flags);
+	spin_unlock_irqrestore(&rdev->priv->lock, flags);
+	spin_lock_init(&priv->lock);
```

### File: `drivers/net/ethernet/renesas/rswitch.h`

**Changed lines:**
```diff
+	spinlock_t lock;	/* lock interrupt registers' control */
+
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
-	if (copied && sock->type == SOCK_SEQPACKET) {
+	if (sock->type == SOCK_SEQPACKET) {
-		goto partial_message;
-	}
-
-	if (head != kcm->seq_skb)
+		if (copied)
+			goto partial_message;
+		if (head != kcm->seq_skb)
+			kfree_skb(head);
+	} else {
-	else if (copied)
-		kcm_tx_msg(head)->last_skb = skb;
+		kcm->seq_skb = NULL;
+	}
```

## Section 7
- **Source**: https://github.com/amir73il/linux/commit/42555f3076d27eaa9be0315d3d67db7c0e62e6ce

### Commit Message
```
[PATCH] ima: annotate iint mutex to avoid lockdep false positive
 warnings

It is not clear that IMA should be nested at all, but as long is it
measures files both on overlayfs and on underlying fs, we need to
annotate the iint mutex to avoid lockdep false positives related to
IMA + overlayfs, same as overlayfs annotates the inode mutex.

Reported-by: syzbot+b42fe626038981fb7bfa@syzkaller.appspotmail.com
Signed-off-by: Amir Goldstein <amir73il@gmail.com>
---
 security/integrity/iint.c | 48 ++++++++++++++++++++++++++++++---------
 1 file changed, 37 insertions(+), 11 deletions(-)
```

### File: `security/integrity/iint.c`

**Changed lines:**
```diff
-static void iint_free(struct integrity_iint_cache *iint)
+#define IMA_MAX_NESTING (FILESYSTEM_MAX_STACK_DEPTH+1)
+
+/*
+ * It is not clear that IMA should be nested at all, but as long is it measures
+ * files both on overlayfs and on underlying fs, we need to annotate the iint
+ * mutex to avoid lockdep false positives related to IMA + overlayfs.
+ * See ovl_lockdep_annotate_inode_mutex_key() for more details.
+ */
+static inline void iint_lockdep_annotate(struct integrity_iint_cache *iint,
+					 struct inode *inode)
+{
+#ifdef CONFIG_LOCKDEP
+	static struct lock_class_key iint_mutex_key[IMA_MAX_NESTING];
+
+	int depth = inode->i_sb->s_stack_depth;
+
+	if (WARN_ON_ONCE(depth < 0 || depth >= IMA_MAX_NESTING))
+		depth = 0;
+
+	lockdep_set_class(&iint->mutex, &iint_mutex_key[depth]);
+#endif
+}
+
+static void iint_init_always(struct integrity_iint_cache *iint,
+			     struct inode *inode)
-	kfree(iint->ima_hash);
+	mutex_init(&iint->mutex);
+	iint_lockdep_annotate(iint, inode);
+}
+
+static void iint_free(struct integrity_iint_cache *iint)
+{
+	kfree(iint->ima_hash);
+	mutex_destroy(&iint->mutex);
+	iint_init_always(iint, inode);
+
-static void init_once(void *foo)
+static void iint_init_once(void *foo)
-	iint->ima_file_status = INTEGRITY_UNKNOWN;
-	iint->ima_mmap_status = INTEGRITY_UNKNOWN;
-	iint->ima_bprm_status = INTEGRITY_UNKNOWN;
-	iint->ima_read_status = INTEGRITY_UNKNOWN;
-	iint->ima_creds_status = INTEGRITY_UNKNOWN;
-	iint->evm_status = INTEGRITY_UNKNOWN;
-	mutex_init(&iint->mutex);
-			      0, SLAB_PANIC, init_once);
+			      0, SLAB_PANIC, iint_init_once);
```

## Section 8
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aed8aee11130a954356200afa3f1b8753e8a9482

### Commit Message
```
[PATCH] pmdomain: Rename the genpd subsystem to pmdomain

It has been pointed out that naming a subsystem "genpd" isn't very
self-explanatory and the acronym itself that means Generic PM Domain, is
known only by a limited group of people.

In a way to improve the situation, let's rename the subsystem to pmdomain,
which ideally should indicate that this is about so called Power Domains or
"PM domains" as we often also use within the Linux Kernel terminology.

Suggested-by: Rafael J. Wysocki <rafael@kernel.org>
Signed-off-by: Ulf Hansson <ulf.hansson@linaro.org>
Reviewed-by: Linus Walleij <linus.walleij@linaro.org>
Acked-by: Arnd Bergmann <arnd@arndb.de>
Acked-by: Heiko Stuebner <heiko@sntech.de>
Acked-by: Rafael J. Wysocki <rafael@kernel.org>
Acked-by: Geert Uytterhoeven <geert+renesas@glider.be>
Link: https://lore.kernel.org/r/20230912221127.487327-1-ulf.hansson@linaro.org
---
 MAINTAINERS                                   | 22 +++++++++----------
 drivers/Makefile                              |  2 +-
 drivers/{genpd => pmdomain}/Makefile          |  0
 drivers/{genpd => pmdomain}/actions/Makefile  |  0
 .../actions/owl-sps-helper.c                  |  0
 drivers/{genpd => pmdomain}/actions/owl-sps.c |  0
 drivers/{genpd => pmdomain}/amlogic/Makefile  |  0
 .../amlogic/meson-ee-pwrc.c                   |  0
 .../amlogic/meson-gx-pwrc-vpu.c               |  0
 .../amlogic/meson-secure-pwrc.c               |  0
 drivers/{genpd => pmdomain}/apple/Makefile    |  0
 .../{genpd => pmdomain}/apple/pmgr-pwrstate.c |  0
 drivers/{genpd => pmdomain}/bcm/Makefile      |  0
 drivers/{genpd => pmdomain}/bcm/bcm-pmb.c     |  0
 .../{genpd => pmdomain}/bcm/bcm2835-power.c   |  0
 .../{genpd => pmdomain}/bcm/bcm63xx-power.c   |  0
 .../bcm/raspberrypi-power.c                   |  0
 drivers/{genpd => pmdomain}/imx/Makefile      |  0
 drivers/{genpd => pmdomain}/imx/gpc.c         |  0
 drivers/{genpd => pmdomain}/imx/gpcv2.c       |  0
 .../{genpd => pmdomain}/imx/imx8m-blk-ctrl.c  
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-F:	drivers/genpd/amlogic/
+F:	drivers/pmdomain/amlogic/
-F:	drivers/genpd/apple/
+F:	drivers/pmdomain/apple/
-F:	drivers/genpd/st/ste-ux500-pm-domain.c
+F:	drivers/pmdomain/st/ste-ux500-pm-domain.c
-F:	drivers/genpd/renesas/
+F:	drivers/pmdomain/renesas/
-F:	drivers/genpd/bcm/bcm63xx-power.c
+F:	drivers/pmdomain/bcm/bcm63xx-power.c
-F:	drivers/genpd/bcm/bcm-pmb.c
+F:	drivers/pmdomain/bcm/bcm-pmb.c
-F:	drivers/genpd/
+F:	drivers/pmdomain/
-F:	drivers/genpd/qcom/cpr.c
+F:	drivers/pmdomain/qcom/cpr.c
-F:	drivers/genpd/starfive/jh71xx-pmu.c
+F:	drivers/pmdomain/starfive/jh71xx-pmu.c
-F:	drivers/genpd/ti/ti_sci_pm_domains.c
+F:	drivers/pmdomain/ti/ti_sci_pm_domains.c
-F:	drivers/genpd/ti/omap_prm.c
+F:	drivers/pmdomain/ti/omap_prm.c
```

### File: `drivers/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_PM_GENERIC_DOMAINS)	+= genpd/
+obj-$(CONFIG_PM_GENERIC_DOMAINS)	+= pmdomain/
```

### File: `drivers/pmdomain/Makefile`

### File: `drivers/pmdomain/actions/Makefile`

### File: `drivers/pmdomain/actions/owl-sps-helper.c`

### File: `drivers/pmdomain/actions/owl-sps.c`

### File: `drivers/pmdomain/amlogic/Makefile`

### File: `drivers/pmdomain/amlogic/meson-ee-pwrc.c`

### File: `drivers/pmdomain/amlogic/meson-gx-pwrc-vpu.c`

### File: `drivers/pmdomain/amlogic/meson-secure-pwrc.c`

### File: `drivers/pmdomain/apple/Makefile`

### File: `drivers/pmdomain/apple/pmgr-pwrstate.c`

### File: `drivers/pmdomain/bcm/Makefile`

### File: `drivers/pmdomain/bcm/bcm-pmb.c`

### File: `drivers/pmdomain/bcm/bcm2835-power.c`

### File: `drivers/pmdomain/bcm/bcm63xx-power.c`

### File: `drivers/pmdomain/bcm/raspberrypi-power.c`

### File: `drivers/pmdomain/imx/Makefile`

### File: `drivers/pmdomain/imx/gpc.c`

### File: `drivers/pmdomain/imx/gpcv2.c`

### File: `drivers/pmdomain/imx/imx8m-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx8mp-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx93-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx93-pd.c`

### File: `drivers/pmdomain/imx/scu-pd.c`

### File: `drivers/pmdomain/mediatek/Makefile`

### File: `drivers/pmdomain/mediatek/mt6795-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8167-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8173-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8183-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8186-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8188-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8192-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8195-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mtk-pm-domains.c`

### File: `drivers/pmdomain/mediatek/mtk-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mtk-scpsys.c`

### File: `drivers/pmdomain/qcom/Makefile`

### File: `drivers/pmdomain/qcom/cpr.c`

### File: `drivers/pmdomain/qcom/rpmhpd.c`

### File: `drivers/pmdomain/qcom/rpmpd.c`

### File: `drivers/pmdomain/renesas/Makefile`

### File: `drivers/pmdomain/renesas/r8a7742-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7743-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7745-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77470-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774a1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774b1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774c0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774e1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7779-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7790-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7791-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7792-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7794-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7795-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7796-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77965-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77970-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77980-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77990-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77995-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779a0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779f0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779g0-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-gen4-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-gen4-sysc.h`

### File: `drivers/pmdomain/renesas/rcar-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-sysc.h`

### File: `drivers/pmdomain/renesas/rmobile-sysc.c`

### File: `drivers/pmdomain/rockchip/Makefile`

### File: `drivers/pmdomain/rockchip/pm-domains.c`

### File: `drivers/pmdomain/samsung/Makefile`

### File: `drivers/pmdomain/samsung/exynos-pm-domains.c`

### File: `drivers/pmdomain/st/Makefile`

### File: `drivers/pmdomain/st/ste-ux500-pm-domain.c`

### File: `drivers/pmdomain/starfive/Makefile`

### File: `drivers/pmdomain/starfive/jh71xx-pmu.c`

### File: `drivers/pmdomain/sunxi/Makefile`

### File: `drivers/pmdomain/sunxi/sun20i-ppu.c`

### File: `drivers/pmdomain/tegra/Makefile`

### File: `drivers/pmdomain/tegra/powergate-bpmp.c`

### File: `drivers/pmdomain/ti/Makefile`

### File: `drivers/pmdomain/ti/omap_prm.c`

### File: `drivers/pmdomain/ti/ti_sci_pm_domains.c`

### File: `drivers/pmdomain/xilinx/Makefile`

### File: `drivers/pmdomain/xilinx/zynqmp-pm-domains.c`
