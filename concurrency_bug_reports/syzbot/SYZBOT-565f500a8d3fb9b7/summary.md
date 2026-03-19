# SYZBOT-565f500a8d3fb9b7 - Syzbot Bug Report

## Title
KCSAN: data-race in fib_create_info / free_fib_info

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=565f500a8d3fb9b7d0a742ce90cd772c1c8cf3dd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0a6e6b3c7db6c34e3d149f09cd714972f8753e3f (ipv4: update fib_info_cnt under spinlock protection)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1428 (net/ipv4/fib_semantics.c:1428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1224 (net/ipv4/fib_trie.c:1224)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1087 (net/ipv4/fib_frontend.c:1087)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1109 (net/ipv4/fib_frontend.c:1109)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1466 (net/ipv4/fib_frontend.c:1466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n391 (kernel/notifier.c:391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n8872 (net/core/dev.c:8872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2719 (net/core/rtnetlink.c:2719)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n3242 (net/core/rtnetlink.c:3242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n3396 (net/core/rtnetlink.c:3396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n3506 (net/core/rtnetlink.c:3506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n5571 (net/core/rtnetlink.c:5571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2496 (net/netlink/af_netlink.c:2496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n5589 (net/core/rtnetlink.c:5589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1319 (net/netlink/af_netlink.c:1319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1345 (net/netlink/af_netlink.c:1345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1921 (net/netlink/af_netlink.c:1921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2492 (net/socket.c:2492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2501 (net/socket.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2499 (net/socket.c:2499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n252 (net/ipv4/fib_semantics.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip_fib.h?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n575 (include/net/ip_fib.h:575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n294 (drivers/net/netdevsim/fib.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n403 (drivers/net/netdevsim/fib.c:403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n431 (drivers/net/netdevsim/fib.c:431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n461 (drivers/net/netdevsim/fib.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n881 (drivers/net/netdevsim/fib.c:881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n1477 (drivers/net/netdevsim/fib.c:1477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2298 (kernel/workqueue.c:2298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2361 (kernel/workqueue.c:2361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n2447 (kernel/workqueue.c:2447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6#n327 (kernel/kthread.c:327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6 (b927dfc67d05)