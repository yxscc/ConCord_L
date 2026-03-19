# SYZBOT-e9cc557752ab126c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_named_reinit

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e9cc557752ab126c1b99
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fdeba99b1e58ecd18c2940c453e19e4ef20ff591 (tipc: fix use-after-free in tipc_bcast_get_mode)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/name_distr.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n344 (net/tipc/name_distr.c:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/name_distr.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n344 (net/tipc/name_distr.c:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/net.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n138 (net/tipc/net.c:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/net.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n150 (net/tipc/net.c:150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/aoe/aoecmd.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n1234 (drivers/block/aoe/aoecmd.c:1234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n293 (arch/x86/entry/entry_64.S:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n494 (mm/kasan/common.c:494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3551 (mm/slab.c:3551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n555 (include/linux/slab.h:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n669 (include/linux/slab.h:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/name_table.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n852 (net/tipc/name_table.c:852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/core.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n79 (net/tipc/core.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n151 (net/core/net_namespace.c:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n341 (net/core/net_namespace.c:341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n482 (net/core/net_namespace.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/nsproxy.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n110 (kernel/nsproxy.c:110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/nsproxy.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n231 (kernel/nsproxy.c:231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n2983 (kernel/fork.c:2983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3051 (kernel/fork.c:3051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3049 (kernel/fork.c:3049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3049 (kernel/fork.c:3049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n384 (arch/x86/entry/common.c:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n316 (mm/kasan/common.c:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n455 (mm/kasan/common.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tipc/core.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n113 (net/tipc/core.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n186 (net/core/net_namespace.c:186)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n603 (net/core/net_namespace.c:603)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/aoe/aoecmd.c?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n1234 (drivers/block/aoe/aoecmd.c:1234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=bcf876870b95592b52519ed4aafcf9d95999bc9c#n293 (arch/x86/entry/entry_64.S:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bcf876870b95592b52519ed4aafcf9d95999bc9c (bcf876870b95)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=04300d66f0a06d572d9f2ad6768c38cabde22179 (04300d66f0a0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=04300d66f0a06d572d9f2ad6768c38cabde22179 (04300d66f0a0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=841eb4012cef84820e5906527b31a854f42b0748 (841eb4012cef)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7dce80c2a526a199ae1447e7a58d4135bb18ff8a (7dce80c2a526)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=cb8e59cc87201af93dfbb6c3dccc8fcad72a09c2 (cb8e59cc8720)