# SYZBOT-37fc8b84ffa2279d - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in get_signal

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=37fc8b84ffa2279d636d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n57 (include/linux/freezer.h:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n67 (include/linux/freezer.h:67)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2613 (kernel/signal.c:2613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n789 (arch/x86/kernel/signal.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n147 (kernel/entry/common.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n171 (kernel/entry/common.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n314 (kernel/entry/common.c:314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1534 (arch/x86/mm/fault.c:1534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n577 (arch/x86/include/asm/idtentry.h:577)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)