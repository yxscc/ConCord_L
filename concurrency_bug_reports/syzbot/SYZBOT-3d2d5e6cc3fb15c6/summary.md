# SYZBOT-3d2d5e6cc3fb15c6 - Syzbot Bug Report

## Title
linux-next test error: possible deadlock in cfg80211_netdev_notifier_call

- **Crash Type**: linux-next test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3d2d5e6cc3fb15c6a0fd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=38ec7c6b6bd69b9ccc1873b9f465d4f16b46b26e (virt_wifi: fix deadlock on RTNL)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/net/cfg80211.h?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5267 (include/net/cfg80211.h:5267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/wireless/core.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1393 (net/wireless/core.c:1393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/net/cfg80211.h?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5267 (include/net/cfg80211.h:5267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/wireless/virt_wifi.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n540 (drivers/net/wireless/virt_wifi.c:540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n72 (net/core/rtnetlink.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5550 (net/core/rtnetlink.c:5550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/net/cfg80211.h?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5267 (include/net/cfg80211.h:5267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/wireless/virt_wifi.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n540 (drivers/net/wireless/virt_wifi.c:540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2829 (kernel/locking/lockdep.c:2829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2872 (kernel/locking/lockdep.c:2872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n3661 (kernel/locking/lockdep.c:3661)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n4899 (kernel/locking/lockdep.c:4899)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5509 (kernel/locking/lockdep.c:5509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5474 (kernel/locking/lockdep.c:5474)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n956 (kernel/locking/mutex.c:956)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/mutex.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1103 (kernel/locking/mutex.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/net/cfg80211.h?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5267 (include/net/cfg80211.h:5267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/wireless/core.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1393 (net/wireless/core.c:1393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/notifier.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2040 (net/core/dev.c:2040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2052 (net/core/dev.c:2052)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2066 (net/core/dev.c:2066)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n10008 (net/core/dev.c:10008)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/wireless/virt_wifi.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n541 (drivers/net/wireless/virt_wifi.c:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n3443 (net/core/rtnetlink.c:3443)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n3491 (net/core/rtnetlink.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n5553 (net/core/rtnetlink.c:5553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1304 (net/netlink/af_netlink.c:1304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1330 (net/netlink/af_netlink.c:1330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1977 (net/socket.c:1977)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1989 (net/socket.c:1989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1985 (net/socket.c:1985)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n1985 (net/socket.c:1985)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=b28241d8a5fa9c5ee743973ace171792138a43e7#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b28241d8a5fa9c5ee743973ace171792138a43e7 (b28241d8a5fa)