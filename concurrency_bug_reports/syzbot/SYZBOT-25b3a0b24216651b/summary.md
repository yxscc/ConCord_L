# SYZBOT-25b3a0b24216651b - Syzbot Bug Report

## Title
possible deadlock in ieee80211_change_mac

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=25b3a0b24216651bc2af
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=74a7c93f45abba538914a65dd2ef2ea7cf7150e2 (wifi: mac80211: fix change_address deadlock during unregister)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/cfg80211.h?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5870 (include/net/cfg80211.h:5870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/iface.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n301 (net/mac80211/iface.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/cfg80211.h?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5870 (include/net/cfg80211.h:5870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/iface.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2253 (net/mac80211/iface.c:2253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2605 (kernel/workqueue.c:2605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2606 (kernel/workqueue.c:2606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n576 (net/core/net_namespace.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/main.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n1486 (net/mac80211/main.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/cfg80211.h?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5870 (include/net/cfg80211.h:5870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/iface.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2253 (net/mac80211/iface.c:2253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n3062 (kernel/locking/lockdep.c:3062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n3855 (kernel/locking/lockdep.c:3855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5136 (kernel/locking/lockdep.c:5136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5753 (kernel/locking/lockdep.c:5753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5718 (kernel/locking/lockdep.c:5718)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/mutex.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n603 (kernel/locking/mutex.c:603)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/mutex.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n747 (kernel/locking/mutex.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/cfg80211.h?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5870 (include/net/cfg80211.h:5870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/iface.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n301 (net/mac80211/iface.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n8855 (net/core/dev.c:8855)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/bonding/bond_main.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2504 (drivers/net/bonding/bond_main.c:2504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/bonding/bond_main.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n3888 (drivers/net/bonding/bond_main.c:3888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/bonding/bond_main.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n4006 (drivers/net/bonding/bond_main.c:4006)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/notifier.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n93 (kernel/notifier.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n1970 (net/core/dev.c:1970)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2008 (net/core/dev.c:2008)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2022 (net/core/dev.c:2022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n10960 (net/core/dev.c:10960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n11016 (net/core/dev.c:11016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/dev.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n10896 (net/core/dev.c:10896)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/netdevice.h?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n3116 (include/linux/netdevice.h:3116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/wireless/core.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n1204 (net/wireless/core.c:1204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/iface.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2278 (net/mac80211/iface.c:2278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mac80211/main.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n1493 (net/mac80211/main.c:1493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/wireless/virtual/mac80211_hwsim.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n5410 (drivers/net/wireless/virtual/mac80211_hwsim.c:5410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/drivers/net/wireless/virtual/mac80211_hwsim.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n6287 (drivers/net/wireless/virtual/mac80211_hwsim.c:6287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n170 (net/core/net_namespace.c:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n614 (net/core/net_namespace.c:614)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/kernel/process.c?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=48533eca606efcf63ef4080ded5618e0b17ee3d7#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=48533eca606efcf63ef4080ded5618e0b17ee3d7 (48533eca606e)