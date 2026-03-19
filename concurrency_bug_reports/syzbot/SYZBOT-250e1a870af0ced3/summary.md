# SYZBOT-250e1a870af0ced3 - Syzbot Bug Report

## Title
KCSAN: data-race in __netlink_dump_start / netlink_recvmsg (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=250e1a870af0ced3e9bd0ab7bd1317c5fb24e166
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a939d14919b799e6fff8a9c80296ca229ba2f8a4 (netlink: annotate accesses to nlk->cb_running)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2399 (net/netlink/af_netlink.c:2399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netlink.h?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n308 (include/linux/netlink.h:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n6130 (net/core/rtnetlink.c:6130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2577 (net/netlink/af_netlink.c:2577)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n6192 (net/core/rtnetlink.c:6192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1942 (net/netlink/af_netlink.c:1942)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1138 (net/socket.c:1138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1851 (include/linux/fs.h:1851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n649 (fs/read_write.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2022 (net/netlink/af_netlink.c:2022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n1017 (net/socket.c:1017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2718 (net/socket.c:2718)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2762 (net/socket.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2856 (net/socket.c:2856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2935 (net/socket.c:2935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2958 (net/socket.c:2958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a79d5c76f705de81cb6b55ad279dde9759da06d2#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a79d5c76f705de81cb6b55ad279dde9759da06d2 (a79d5c76f705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6015b1aca1a233379625385feb01dd014aca60b5 (6015b1aca1a2)