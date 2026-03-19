# SYZBOT-64cb3f44bda25ec4 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in schedule_debug

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=64cb3f44bda25ec44ad9463dd24bfd00a3a93ce4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7072a355ba191c08b0579f0f66e3eba0e28bf818 (netfilter: nfnetlink: add a missing rcu_read_unlock())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4912 (kernel/sched/core.c:4912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4912 (kernel/sched/core.c:4912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n5038 (kernel/sched/core.c:5038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n5307 (kernel/sched/core.c:5307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n5332 (kernel/sched/core.c:5332)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/thunk_64.S?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n35 (arch/x86/entry/thunk_64.S:35)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n711 (mm/swap.c:711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n326 (mm/swap_state.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n49 (mm/mmu_gather.c:49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n242 (mm/mmu_gather.c:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n249 (mm/mmu_gather.c:249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1336 (mm/memory.c:1336)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1374 (mm/memory.c:1374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1403 (mm/memory.c:1403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1424 (mm/memory.c:1424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1445 (mm/memory.c:1445)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1522 (mm/memory.c:1522)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n3224 (mm/mmap.c:3224)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1091 (kernel/fork.c:1091)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n502 (kernel/exit.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n813 (kernel/exit.c:813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n923 (kernel/exit.c:923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2818 (kernel/signal.c:2818)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n789 (arch/x86/kernel/signal.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n147 (kernel/entry/common.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n171 (kernel/entry/common.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)