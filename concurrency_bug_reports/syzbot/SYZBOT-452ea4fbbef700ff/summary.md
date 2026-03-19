# SYZBOT-452ea4fbbef700ff - Syzbot Bug Report

## Title
possible deadlock in cfg80211_netdev_notifier_call (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=452ea4fbbef700ff0a56
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d5befb224edbe53056c2c18999d630dafb4a08b9 (mac80211: fix deadlock in AP/VLAN handling)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/cfg80211.h?id=b741596468b010af2846b75f5e75a842ce344a6e#n5273 (include/net/cfg80211.h:5273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/core.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1429 (net/wireless/core.c:1429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/cfg80211.h?id=b741596468b010af2846b75f5e75a842ce344a6e#n5273 (include/net/cfg80211.h:5273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n644 (net/mac80211/iface.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev_ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n504 (net/core/dev_ioctl.c:504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/cfg80211.h?id=b741596468b010af2846b75f5e75a842ce344a6e#n5273 (include/net/cfg80211.h:5273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n644 (net/mac80211/iface.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n2831 (kernel/locking/lockdep.c:2831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n2874 (kernel/locking/lockdep.c:2874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n3663 (kernel/locking/lockdep.c:3663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n4902 (kernel/locking/lockdep.c:4902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n5512 (kernel/locking/lockdep.c:5512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n5477 (kernel/locking/lockdep.c:5477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n949 (kernel/locking/mutex.c:949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1096 (kernel/locking/mutex.c:1096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/cfg80211.h?id=b741596468b010af2846b75f5e75a842ce344a6e#n5273 (include/net/cfg80211.h:5273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/core.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1429 (net/wireless/core.c:1429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n2121 (net/core/dev.c:2121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n2133 (net/core/dev.c:2133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n2147 (net/core/dev.c:2147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1667 (net/core/dev.c:1667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1718 (net/core/dev.c:1718)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1744 (net/core/dev.c:1744)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1738 (net/core/dev.c:1738)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n486 (net/mac80211/iface.c:486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/iface.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n645 (net/mac80211/iface.c:645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1693 (net/core/dev.c:1693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1705 (net/core/dev.c:1705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n8739 (net/core/dev.c:8739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n8812 (net/core/dev.c:8812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev_ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n254 (net/core/dev_ioctl.c:254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev_ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n505 (net/core/dev_ioctl.c:505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1062 (net/socket.c:1062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1179 (net/socket.c:1179)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1069 (fs/ioctl.c:1069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b741596468b010af2846b75f5e75a842ce344a6e#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b741596468b010af2846b75f5e75a842ce344a6e (b741596468b0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=5cb4a593821f1964d7176b2e48e019ab5a5d4353 (5cb4a593821f)