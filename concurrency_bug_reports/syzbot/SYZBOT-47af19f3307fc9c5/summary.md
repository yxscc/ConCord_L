# SYZBOT-47af19f3307fc9c5 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tipc_named_reinit (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=47af19f3307fc9c5c82e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=911600bf5a5e84bfda4d33ee32acc75ecf6159f0 (tipc: fix use-after-free Read in tipc_named_reinit)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/name_distr.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n413 (net/tipc/name_distr.c:413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n313 (mm/kasan/report.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n429 (mm/kasan/report.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n491 (mm/kasan/report.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/name_distr.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n413 (net/tipc/name_distr.c:413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/net.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n138 (net/tipc/net.c:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n298 (arch/x86/entry/entry_64.S:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2441 (mm/page_alloc.c:2441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n4182 (mm/page_alloc.c:4182)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n5408 (mm/page_alloc.c:5408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/mempolicy.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2272 (mm/mempolicy.c:2272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab_common.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n953 (mm/slab_common.c:953)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab_common.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n969 (mm/slab_common.c:969)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n510 (include/linux/slab.h:510)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n574 (include/linux/slab.h:574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n714 (include/linux/slab.h:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/name_table.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n891 (net/tipc/name_table.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/core.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n80 (net/tipc/core.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n134 (net/core/net_namespace.c:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n325 (net/core/net_namespace.c:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n471 (net/core/net_namespace.c:471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/nsproxy.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n110 (kernel/nsproxy.c:110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/nsproxy.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n226 (kernel/nsproxy.c:226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3132 (kernel/fork.c:3132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3203 (kernel/fork.c:3203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3201 (kernel/fork.c:3201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3201 (kernel/fork.c:3201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/page_owner.h?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n24 (include/linux/page_owner.h:24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n1356 (mm/page_alloc.c:1356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n1406 (mm/page_alloc.c:1406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3328 (mm/page_alloc.c:3328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/page_alloc.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n3423 (mm/page_alloc.c:3423)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/tipc/core.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n117 (net/tipc/core.c:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n162 (net/core/net_namespace.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/net_namespace.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n594 (net/core/net_namespace.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/workqueue.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf#n298 (arch/x86/entry/entry_64.S:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=17d49e6e8012a9e30f8aab7af82f6a14ca25afaf (17d49e6e8012)