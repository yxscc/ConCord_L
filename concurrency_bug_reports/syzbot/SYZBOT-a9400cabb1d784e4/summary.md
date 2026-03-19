# SYZBOT-a9400cabb1d784e4 - Syzbot Bug Report

## Title
KCSAN: data-race in ipv6_mc_down / mld_ifc_work (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a9400cabb1d784e49abf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2e7ef287f07c74985f1bf2858bedc62bd9ebf155 (ipv6: mcast: fix data-race in ipv6_mc_down / mld_ifc_work)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2652 (net/ipv6/mcast.c:2652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2633 (kernel/workqueue.c:2633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2706 (kernel/workqueue.c:2706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2787 (kernel/workqueue.c:2787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n242 (arch/x86/entry/entry_64.S:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n1080 (net/ipv6/mcast.c:1080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2725 (net/ipv6/mcast.c:2725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/addrconf.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n3941 (net/ipv6/addrconf.c:3941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n93 (kernel/notifier.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n461 (kernel/notifier.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n8725 (net/core/dev.c:8725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2910 (net/core/rtnetlink.c:2910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n3452 (net/core/rtnetlink.c:3452)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n3711 (net/core/rtnetlink.c:3711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n3748 (net/core/rtnetlink.c:3748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n6615 (net/core/rtnetlink.c:6615)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2543 (net/netlink/af_netlink.c:2543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n6633 (net/core/rtnetlink.c:6633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n1341 (net/netlink/af_netlink.c:1341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n1367 (net/netlink/af_netlink.c:1367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n1908 (net/netlink/af_netlink.c:1908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2584 (net/socket.c:2584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2638 (net/socket.c:2638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2676 (net/socket.c:2676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1b1934dbbdcf9aa2d507932ff488cec47999cf3f (1b1934dbbdcf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8735c7c84d1bc5c3e481c02b6b6163bdefe4132f (8735c7c84d1b)