# SYZBOT-416221ddbd2fdfe2 - Syzbot Bug Report

## Title
possible deadlock in cleanup_net (3)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=416221ddbd2fdfe2998e80431f85e8b264186f0a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e759e1e4a4bd2926d082afe56046a90224433a31 (net: revert RTNL changes in unregister_netdevice_many_notify())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n10272 (net/core/dev.c:10272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n11792 (net/core/dev.c:11792)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n1257 (init/main.c:1257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n606 (net/core/net_namespace.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/cfg80211.h?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n6061 (include/net/cfg80211.h:6061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n2280 (net/mac80211/iface.c:2280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n2076 (kernel/locking/lockdep.c:2076)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n2208 (kernel/locking/lockdep.c:2208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3163 (kernel/locking/lockdep.c:3163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3282 (kernel/locking/lockdep.c:3282)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3906 (kernel/locking/lockdep.c:3906)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n5228 (kernel/locking/lockdep.c:5228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n5851 (kernel/locking/lockdep.c:5851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n585 (kernel/locking/mutex.c:585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n730 (kernel/locking/mutex.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n10272 (net/core/dev.c:10272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n11792 (net/core/dev.c:11792)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n11875 (net/core/dev.c:11875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n11741 (net/core/dev.c:11741)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3329 (include/linux/netdevice.h:3329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/core.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n1251 (net/wireless/core.c:1251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n2305 (net/mac80211/iface.c:2305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/main.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n1681 (net/mac80211/main.c:1681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireless/virtual/mac80211_hwsim.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n5664 (drivers/net/wireless/virtual/mac80211_hwsim.c:5664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireless/virtual/mac80211_hwsim.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n6544 (drivers/net/wireless/virtual/mac80211_hwsim.c:6544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n172 (net/core/net_namespace.c:172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n652 (net/core/net_namespace.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3236 (kernel/workqueue.c:3236)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3317 (kernel/workqueue.c:3317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n3398 (kernel/workqueue.c:3398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=9c5968db9e625019a0ee5226c7eebef5519d366a#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9c5968db9e625019a0ee5226c7eebef5519d366a (9c5968db9e62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805ba04cb7ccfc7d72e834ebd796e043142156ba (805ba04cb7cc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805ba04cb7ccfc7d72e834ebd796e043142156ba (805ba04cb7cc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805ba04cb7ccfc7d72e834ebd796e043142156ba (805ba04cb7cc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805ba04cb7ccfc7d72e834ebd796e043142156ba (805ba04cb7cc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805ba04cb7ccfc7d72e834ebd796e043142156ba (805ba04cb7cc)