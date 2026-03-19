# SYZBOT-e228f5d6e944ea8f - Syzbot Bug Report

## Title
KCSAN: data-race in dev_activate / qdisc_lookup_rcu

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e228f5d6e944ea8fb6f64c93685d301948a3e590
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5891cd5ec46c2c2eb6427cb54d214b149635dd0e (net_sched: add __rcu annotation to netdev->qdisc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1167 (net/sched/sch_generic.c:1167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1221 (net/sched/sch_generic.c:1221)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1416 (net/core/dev.c:1416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n8139 (net/core/dev.c:8139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n3150 (net/core/rtnetlink.c:3150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n3489 (net/core/rtnetlink.c:3489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n3529 (net/core/rtnetlink.c:3529)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n5594 (net/core/rtnetlink.c:5594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n5612 (net/core/rtnetlink.c:5612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1317 (net/netlink/af_netlink.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1343 (net/netlink/af_netlink.c:1343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2496 (net/socket.c:2496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2505 (net/socket.c:2505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_api.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n323 (net/sched/sch_api.c:323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/cls_api.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1050 (net/sched/cls_api.c:1050)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/cls_api.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2211 (net/sched/cls_api.c:2211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n5585 (net/core/rtnetlink.c:5585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n5612 (net/core/rtnetlink.c:5612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1317 (net/netlink/af_netlink.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1343 (net/netlink/af_netlink.c:1343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2496 (net/socket.c:2496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2505 (net/socket.c:2505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f1baf68e1383f6ed93eb9cff2866d46562607a43#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f1baf68e1383f6ed93eb9cff2866d46562607a43 (f1baf68e1383)