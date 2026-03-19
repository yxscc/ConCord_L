# SYZBOT-b7815afe7d2bad35 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __get_free_pages

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b7815afe7d2bad35d81dd3d8139cb9764f8bff00
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n616 (kernel/workqueue.c:616)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n643 (kernel/workqueue.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2246 (kernel/workqueue.c:2246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2250 (kernel/workqueue.c:2250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4947 (mm/page_alloc.c:4947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4991 (mm/page_alloc.c:4991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2277 (mm/mempolicy.c:2277)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/gfp.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n561 (include/linux/gfp.h:561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n5044 (mm/page_alloc.c:5044)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/shadow.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n260 (mm/kasan/shadow.c:260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/shadow.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n251 (mm/kasan/shadow.c:251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2414 (mm/memory.c:2414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2450 (mm/memory.c:2450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2478 (mm/memory.c:2478)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2506 (mm/memory.c:2506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2533 (mm/memory.c:2533)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1243 (mm/vmalloc.c:1243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2096 (mm/vmalloc.c:2096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2571 (mm/vmalloc.c:2571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n244 (kernel/fork.c:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n864 (kernel/fork.c:864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1949 (kernel/fork.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2502 (kernel/fork.c:2502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2554 (kernel/fork.c:2554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n133 (kernel/umh.c:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n164 (kernel/umh.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2275 (kernel/workqueue.c:2275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2421 (kernel/workqueue.c:2421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)