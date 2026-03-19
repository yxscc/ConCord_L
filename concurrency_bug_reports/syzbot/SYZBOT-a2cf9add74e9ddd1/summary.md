# SYZBOT-a2cf9add74e9ddd1 - Syzbot Bug Report

## Title
KCSAN: data-race in dev_graft_qdisc / qdisc_lookup_rcu

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a2cf9add74e9ddd14bd780d8db31e3a83206ed3b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d636fc5dd692c8f4e00ae6e0359c0eceeb5d9bdb (net: sched: add rcu annotations around qdisc->qdisc_sleeping)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_api.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n331 (net/sched/sch_api.c:331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/cls_api.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1174 (net/sched/cls_api.c:1174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/cls_api.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2547 (net/sched/cls_api.c:2547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n6386 (net/core/rtnetlink.c:6386)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2546 (net/netlink/af_netlink.c:2546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n6413 (net/core/rtnetlink.c:6413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1913 (net/netlink/af_netlink.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2557 (net/socket.c:2557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2586 (net/socket.c:2586)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2595 (net/socket.c:2595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2593 (net/socket.c:2593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2593 (net/socket.c:2593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1115 (net/sched/sch_generic.c:1115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_api.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1103 (net/sched/sch_api.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_api.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1693 (net/sched/sch_api.c:1693)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n6395 (net/core/rtnetlink.c:6395)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2546 (net/netlink/af_netlink.c:2546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n6413 (net/core/rtnetlink.c:6413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n1913 (net/netlink/af_netlink.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2557 (net/socket.c:2557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2586 (net/socket.c:2586)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2595 (net/socket.c:2595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2593 (net/socket.c:2593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n2593 (net/socket.c:2593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0d85b27b0cc6b5cf54567c5ad913a247a71583ce (0d85b27b0cc6)