# Patch Context: SYZBOT-377b71db585c9c70

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=8ef890df4031121a94407c84659125cbccd3fdbe

### Commit Message
```
[PATCH] net: move misc netdev_lock flavors to a separate header

Move the more esoteric helpers for netdev instance lock to
a dedicated header. This avoids growing netdevice.h to infinity
and makes rebuilding the kernel much faster (after touching
the header with the helpers).

The main netdev_lock() / netdev_unlock() functions are used
in static inlines in netdevice.h and will probably be used
most commonly, so keep them in netdevice.h.

Acked-by: Stanislav Fomichev <sdf@fomichev.me>
Link: https://patch.msgid.link/20250307183006.2312761-1-kuba@kernel.org
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 drivers/net/bonding/bond_main.c               |  1 +
 drivers/net/dummy.c                           |  1 +
 drivers/net/ethernet/broadcom/bnxt/bnxt.c     |  1 +
 drivers/net/ethernet/broadcom/bnxt/bnxt_xdp.c |  1 +
 drivers/net/ethernet/intel/iavf/iavf_main.c   |  1 +
 drivers/net/ethernet/microsoft/mana/mana_en.c |  1 +
 drivers/net/geneve.c                          |  1 +
 drivers/net/hamradio/bpqether.c               |  1 +
 drivers/net/hyperv/netvsc_drv.c               |  1 +
 drivers/net/ipvlan/ipvlan_main.c              |  1 +
 drivers/net/loopback.c                        |  1 +
 drivers/net/macsec.c                          |  1 +
 drivers/net/macvlan.c                         |  1 +
 drivers/net/netdevsim/netdev.c                |  1 +
 drivers/net/ppp/ppp_generic.c                 |  1 +
 drivers/net/team/team_core.c                  |  1 +
 drivers/net/veth.c                            |  1 +
 drivers/net/vrf.c                             |  1 +
 drivers/net/vxlan/vxlan_core.c                |  1 +
 include/linux/netdevice.h                     | 81 +----------------
 include/net/netdev_lock.h                     | 89 +++++++++++++++++++
 kernel/bpf/offload.c                          |  1 +
 net/8021q/vlan_dev.c                          |  1 +
 net/bluetooth/6lowpan.c                       |  1 +
 net/bridge/br_device.c                        |  2 +
 n
```

### File: `drivers/net/bonding/bond_main.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/dummy.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ethernet/broadcom/bnxt/bnxt_xdp.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ethernet/intel/iavf/iavf_main.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ethernet/microsoft/mana/mana_en.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/geneve.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/hamradio/bpqether.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/hyperv/netvsc_drv.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ipvlan/ipvlan_main.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/loopback.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/macsec.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/macvlan.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/netdevsim/netdev.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/ppp/ppp_generic.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/team/team_core.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/veth.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/vrf.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `drivers/net/vxlan/vxlan_core.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `include/linux/netdevice.h`

**Changed lines:**
```diff
-static inline int netdev_lock_cmp_fn(const struct lockdep_map *a,
-				     const struct lockdep_map *b)
-{
-	/* Only lower devices currently grab the instance lock, so no
-	 * real ordering issues can occur. In the near future, only
-	 * hardware devices will grab instance lock which also does not
-	 * involve any ordering. Suppress lockdep ordering warnings
-	 * until (if) we start grabbing instance lock on pure SW
-	 * devices (bond/team/veth/etc).
-	 */
-	if (a == b)
-		return 0;
-	return -1;
-}
-
-#define netdev_lockdep_set_classes(dev)				\
-{								\
-	static struct lock_class_key qdisc_tx_busylock_key;	\
-	static struct lock_class_key qdisc_xmit_lock_key;	\
-	static struct lock_class_key dev_addr_list_lock_key;	\
-	static struct lock_class_key dev_instance_lock_key;	\
-	unsigned int i;						\
-								\
-	(dev)->qdisc_tx_busylock = &qdisc_tx_busylock_key;	\
-	lockdep_set_class(&(dev)->addr_list_lock,		\
-			  &dev_addr_list_lock_key);		\
-	lockdep_set_class(&(dev)->lock,				\
-			  &dev_instance_lock_key);		\
-	lock_set_cmp_fn(&dev->lock, netdev_lock_cmp_fn, NULL);	\
-	for (i = 0; i < (dev)->num_tx_queues; i++)		\
-		lockdep_set_class(&(dev)->_tx[i]._xmit_lock,	\
-				  &qdisc_xmit_lock_key);	\
-}
-
-static inline bool netdev_trylock(struct net_device *dev)
-{
-	return mutex_trylock(&dev->lock);
-}
-
-
-static inline void netdev_assert_locked(struct net_device *dev)
-{
-	lockdep_assert_held(&dev->lock);
-}
-
-static inline void netdev_assert_locked_or_invisible(struct net_device *dev)
-{
-	if (dev->reg_state == NETREG_REGISTERED ||
-	    dev->reg_state == NETREG_UNREGISTERING)
-		netdev_assert_locked(dev);
... (truncated)
```

### File: `include/net/netdev_lock.h`

**Changed lines:**
```diff
+/* SPDX-License-Identifier: GPL-2.0-or-later */
+
+#ifndef _NET_NETDEV_LOCK_H
+#define _NET_NETDEV_LOCK_H
+
+#include <linux/lockdep.h>
+#include <linux/netdevice.h>
+
+static inline bool netdev_trylock(struct net_device *dev)
+{
+	return mutex_trylock(&dev->lock);
+}
+
+static inline void netdev_assert_locked(struct net_device *dev)
+{
+	lockdep_assert_held(&dev->lock);
+}
+
+static inline void netdev_assert_locked_or_invisible(struct net_device *dev)
+{
+	if (dev->reg_state == NETREG_REGISTERED ||
+	    dev->reg_state == NETREG_UNREGISTERING)
+		netdev_assert_locked(dev);
+}
+
+static inline bool netdev_need_ops_lock(struct net_device *dev)
+{
+	bool ret = dev->request_ops_lock || !!dev->queue_mgmt_ops;
+
+#if IS_ENABLED(CONFIG_NET_SHAPER)
+	ret |= !!dev->netdev_ops->net_shaper_ops;
+#endif
+
+	return ret;
+}
+
+static inline void netdev_lock_ops(struct net_device *dev)
+{
+	if (netdev_need_ops_lock(dev))
+		netdev_lock(dev);
+}
+
+static inline void netdev_unlock_ops(struct net_device *dev)
+{
+	if (netdev_need_ops_lock(dev))
+		netdev_unlock(dev);
+}
+
+static inline void netdev_ops_assert_locked(struct net_device *dev)
+{
... (truncated)
```

### File: `kernel/bpf/offload.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/8021q/vlan_dev.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/bluetooth/6lowpan.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/bridge/br_device.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
+
```

### File: `net/core/dev.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/core/dev.h`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/core/dev_api.c`

**Changed lines:**
```diff
+
+#include <net/netdev_lock.h>
```

### File: `net/core/dev_ioctl.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/core/net-sysfs.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/core/rtnetlink.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/dsa/conduit.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/cabletest.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/cmis_fw_update.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/features.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
+
```

### File: `net/ethtool/ioctl.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/module.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/netlink.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/phy.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ethtool/rss.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
+
```

### File: `net/ethtool/tsinfo.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ieee802154/6lowpan/core.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ipv4/ip_tunnel.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ipv6/ip6_gre.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ipv6/ip6_tunnel.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ipv6/ip6_vti.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/ipv6/sit.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/l2tp/l2tp_eth.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/sched/sch_api.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/xdp/xsk.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

### File: `net/xdp/xsk_buff_pool.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7220e8f4d4eec0b2f682eef45e2d36c092738413

### Commit Message
```
[PATCH] net: lapbether: use netdev_lockdep_set_classes() helper

drivers/net/wan/lapbether.c uses stacked devices.
Like similar drivers, it must use netdev_lockdep_set_classes()
to avoid LOCKDEP splats.

This is similar to commit 9bfc9d65a1dc ("hamradio:
use netdev_lockdep_set_classes() helper")

Fixes: 7e4d784f5810 ("net: hold netdev instance lock during rtnetlink operations")
Reported-by: syzbot+377b71db585c9c705f8e@syzkaller.appspotmail.com
Closes: https://lore.kernel.org/lkml/67cd611c.050a0220.14db68.0073.GAE@google.com/T/#u
Signed-off-by: Eric Dumazet <edumazet@google.com>
Acked-by: Stanislav Fomichev <sdf@fomichev.me>
Link: https://patch.msgid.link/20250327144439.2463509-1-edumazet@google.com
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 drivers/net/wan/lapbether.c | 2 ++
 1 file changed, 2 insertions(+)
```

### File: `drivers/net/wan/lapbether.c`

**Changed lines:**
```diff
+#include <net/netdev_lock.h>
+	netdev_lockdep_set_classes(dev);
```
