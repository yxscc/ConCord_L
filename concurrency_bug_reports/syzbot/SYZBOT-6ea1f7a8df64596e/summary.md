# SYZBOT-6ea1f7a8df64596e - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_bcast_get_mode

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6ea1f7a8df64596ef4d7
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fdeba99b1e58ecd18c2940c453e19e4ef20ff591 (tipc: fix use-after-free in tipc_bcast_get_mode)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/bcast.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n759 (net/tipc/bcast.c:759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/bcast.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n759 (net/tipc/bcast.c:759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/node.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n1744 (net/tipc/node.c:1744)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/name_table.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n752 (net/tipc/name_table.c:752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/net.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n141 (net/tipc/net.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/net.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n131 (net/tipc/net.c:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/net.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n150 (net/tipc/net.c:150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n291 (kernel/kthread.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n293 (arch/x86/entry/entry_64.S:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n494 (mm/kasan/common.c:494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3551 (mm/slab.c:3551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n555 (include/linux/slab.h:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n669 (include/linux/slab.h:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/bcast.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n689 (net/tipc/bcast.c:689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/core.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n85 (net/tipc/core.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n151 (net/core/net_namespace.c:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n341 (net/core/net_namespace.c:341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n482 (net/core/net_namespace.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/nsproxy.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n110 (kernel/nsproxy.c:110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/nsproxy.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n231 (kernel/nsproxy.c:231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n2979 (kernel/fork.c:2979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3047 (kernel/fork.c:3047)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3045 (kernel/fork.c:3045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3045 (kernel/fork.c:3045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n384 (arch/x86/entry/common.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n316 (mm/kasan/common.c:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n455 (mm/kasan/common.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/bcast.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n721 (net/tipc/bcast.c:721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/core.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n112 (net/tipc/core.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n186 (net/core/net_namespace.c:186)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n603 (net/core/net_namespace.c:603)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n291 (kernel/kthread.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004#n293 (arch/x86/entry/entry_64.S:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=bd0b33b24897ba9ddad221e8ac5b6f0e38a2e004 (bd0b33b24897)