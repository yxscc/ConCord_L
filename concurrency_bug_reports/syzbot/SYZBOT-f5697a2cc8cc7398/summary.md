# SYZBOT-f5697a2cc8cc7398 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ipvlan_queue_xmit (3)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f5697a2cc8cc739814a87d3755258160e812c9dd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=81225b2ea161af48e093f58e8dfee6d705b16af4 (ipvlan: Fix out-of-bound bugs caused by unset skb->mac_header)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/etherdevice.h?id=200e340f2196d7fd427a5810d06e893b932f145a#n349 (include/linux/etherdevice.h:349)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n598 (drivers/net/ipvlan/ipvlan_core.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n644 (drivers/net/ipvlan/ipvlan_core.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n313 (mm/kasan/report.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n429 (mm/kasan/report.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n491 (mm/kasan/report.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/etherdevice.h?id=200e340f2196d7fd427a5810d06e893b932f145a#n349 (include/linux/etherdevice.h:349)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n598 (drivers/net/ipvlan/ipvlan_core.c:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n644 (drivers/net/ipvlan/ipvlan_core.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_main.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n220 (drivers/net/ipvlan/ipvlan_main.c:220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=200e340f2196d7fd427a5810d06e893b932f145a#n4805 (include/linux/netdevice.h:4805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=200e340f2196d7fd427a5810d06e893b932f145a#n4819 (include/linux/netdevice.h:4819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n4311 (net/core/dev.c:4311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=200e340f2196d7fd427a5810d06e893b932f145a#n3007 (include/linux/netdevice.h:3007)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n282 (net/packet/af_packet.c:282)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n3073 (net/packet/af_packet.c:3073)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n3104 (net/packet/af_packet.c:3104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n734 (net/socket.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n2120 (net/socket.c:2120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n2132 (net/socket.c:2132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n2128 (net/socket.c:2128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n2128 (net/socket.c:2128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=200e340f2196d7fd427a5810d06e893b932f145a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=200e340f2196d7fd427a5810d06e893b932f145a (200e340f2196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b927dfc67d05a72167ab980c375ed98b2ee9c2c6 (b927dfc67d05)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=625acffd7ae2c52898d249e6c5c39f348db0d8df (625acffd7ae2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4fa56ad0d12e24df768c98bffe9039f915d1bc02 (4fa56ad0d12e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4fa56ad0d12e24df768c98bffe9039f915d1bc02 (4fa56ad0d12e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ec85c95b0c90a17413901b018e8ade7b9eae7cad (ec85c95b0c90)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2c85ebc57b3e1817b6ce1a6b703928e113a90442 (2c85ebc57b3e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=52a02554673122486ecb36c36387d91cf9544986 (52a025546731)