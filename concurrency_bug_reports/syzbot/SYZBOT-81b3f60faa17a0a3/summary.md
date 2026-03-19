# SYZBOT-81b3f60faa17a0a3 - Syzbot Bug Report

## Title
KCSAN: data-race in bond_3ad_initiate_agg_selection / bond_3ad_state_machine_handler (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=81b3f60faa17a0a3fc791255662af913b56eab6a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9ceaf6f76b203682bb6100e14b3d7da4c0bedde8 (bonding: fix data-races around agg_select_timer)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_3ad.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2317 (drivers/net/bonding/bond_3ad.c:2317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2454 (kernel/workqueue.c:2454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n377 (kernel/kthread.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_3ad.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1998 (drivers/net/bonding/bond_3ad.c:1998)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_main.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n3967 (drivers/net/bonding/bond_main.c:3967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1407 (net/core/dev.c:1407)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1443 (net/core/dev.c:1443)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/bonding/bond_main.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1937 (drivers/net/bonding/bond_main.c:1937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2532 (net/core/rtnetlink.c:2532)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2736 (net/core/rtnetlink.c:2736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n3414 (net/core/rtnetlink.c:3414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n3529 (net/core/rtnetlink.c:3529)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n5594 (net/core/rtnetlink.c:5594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n5612 (net/core/rtnetlink.c:5612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1317 (net/netlink/af_netlink.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1343 (net/netlink/af_netlink.c:1343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2496 (net/socket.c:2496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2505 (net/socket.c:2505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754e0b0e35608ed5206d6a67a791563c631cec07#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=754e0b0e35608ed5206d6a67a791563c631cec07 (754e0b0e3560)