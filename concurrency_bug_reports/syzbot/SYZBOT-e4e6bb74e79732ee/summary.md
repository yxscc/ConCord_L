# SYZBOT-e4e6bb74e79732ee - Syzbot Bug Report

## Title
KCSAN: data-race in bond_alb_init_slave / bond_alb_monitor

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e4e6bb74e79732eeb3e9fb80ea2de39cd8be1908
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dac8e00fb640e9569cdeefd3ce8a75639e5d0711 (bonding: make tx_rebalance_counter an atomic)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_alb.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1613 (drivers/net/bonding/bond_alb.c:1613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_main.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1949 (drivers/net/bonding/bond_main.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2521 (net/core/rtnetlink.c:2521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n3475 (net/core/rtnetlink.c:3475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n3506 (net/core/rtnetlink.c:3506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n5571 (net/core/rtnetlink.c:5571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2491 (net/netlink/af_netlink.c:2491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n5589 (net/core/rtnetlink.c:5589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1319 (net/netlink/af_netlink.c:1319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1345 (net/netlink/af_netlink.c:1345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1916 (net/netlink/af_netlink.c:1916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2492 (net/socket.c:2492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2501 (net/socket.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_alb.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n1511 (drivers/net/bonding/bond_alb.c:1511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2298 (kernel/workqueue.c:2298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n2445 (kernel/workqueue.c:2445)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=d58071a8a76d779eedab38033ae4c821c30295a5#n327 (kernel/kthread.c:327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d58071a8a76d779eedab38033ae4c821c30295a5 (d58071a8a76d)