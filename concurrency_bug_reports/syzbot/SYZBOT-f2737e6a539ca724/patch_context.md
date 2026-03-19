# Patch Context: SYZBOT-f2737e6a539ca724

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0bef512012b1cd8820f0c9ec80e5f8ceb43fdd59

### Commit Message
```
[PATCH] net: add netdev_lockdep_set_classes() to virtual drivers

Based on a syzbot report, it appears many virtual
drivers do not yet use netdev_lockdep_set_classes(),
triggerring lockdep false positives.

WARNING: possible recursive locking detected
6.8.0-rc4-next-20240212-syzkaller #0 Not tainted

syz-executor.0/19016 is trying to acquire lock:
 ffff8880162cb298 (_xmit_ETHER#2){+.-.}-{2:2}, at: spin_lock include/linux/spinlock.h:351 [inline]
 ffff8880162cb298 (_xmit_ETHER#2){+.-.}-{2:2}, at: __netif_tx_lock include/linux/netdevice.h:4452 [inline]
 ffff8880162cb298 (_xmit_ETHER#2){+.-.}-{2:2}, at: sch_direct_xmit+0x1c4/0x5f0 net/sched/sch_generic.c:340

but task is already holding lock:
 ffff8880223db4d8 (_xmit_ETHER#2){+.-.}-{2:2}, at: spin_lock include/linux/spinlock.h:351 [inline]
 ffff8880223db4d8 (_xmit_ETHER#2){+.-.}-{2:2}, at: __netif_tx_lock include/linux/netdevice.h:4452 [inline]
 ffff8880223db4d8 (_xmit_ETHER#2){+.-.}-{2:2}, at: sch_direct_xmit+0x1c4/0x5f0 net/sched/sch_generic.c:340

other info that might help us debug this:
 Possible unsafe locking scenario:

       CPU0
  lock(_xmit_ETHER#2);
  lock(_xmit_ETHER#2);

 *** DEADLOCK ***

 May be due to missing lock nesting notation

9 locks held by syz-executor.0/19016:
  #0: ffffffff8f385208 (rtnl_mutex){+.+.}-{3:3}, at: rtnl_lock net/core/rtnetlink.c:79 [inline]
  #0: ffffffff8f385208 (rtnl_mutex){+.+.}-{3:3}, at: rtnetlink_rcv_msg+0x82c/0x1040 net/core/rtnetlink.c:6603
  #1: ffffc90000a08c00 ((&in_dev->mr_ifc_timer)){+.-.}-{0:0}, at: call_timer_fn+0xc0/0x600 kernel/time/timer.c:1697
  #2: ffffffff8e131520 (rcu_read_lock){....}-{1:2}, at: rcu_lock_acquire include/linux/rcupdate.h:298 [inline]
  #2: ffffffff8e131520 (rcu_read_lock){....}-{1:2}, at: rcu_read_lock include/linux/rcupdate.h:750 [inline]
  #2: ffffffff8e131520 (rcu_read_lock){....}-{1:2}, at: ip_finish_output2+0x45f/0x1360 net/ipv4/ip_output.c:228
  #3: ffffffff8e131580 (rcu_read_lock_bh){....}-{1:2}, at: local_bh_disable include/linux/botto
```

### File: `drivers/net/dummy.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `drivers/net/geneve.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `drivers/net/loopback.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `drivers/net/veth.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `drivers/net/vxlan/vxlan_core.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `net/ipv4/ip_tunnel.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `net/ipv6/ip6_gre.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
+	netdev_lockdep_set_classes(dev);
```

### File: `net/ipv6/ip6_tunnel.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `net/ipv6/ip6_vti.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```

### File: `net/ipv6/sit.c`

**Changed lines:**
```diff
+	netdev_lockdep_set_classes(dev);
```
