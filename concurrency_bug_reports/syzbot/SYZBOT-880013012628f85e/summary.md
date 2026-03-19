# SYZBOT-880013012628f85e - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in do_nanosleep

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=880013012628f85ec928c4cb5e0a9d2f346d5da4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n57 (include/linux/freezer.h:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n67 (include/linux/freezer.h:67)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n128 (include/linux/freezer.h:128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n173 (include/linux/freezer.h:173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1896 (kernel/time/hrtimer.c:1896)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1949 (kernel/time/hrtimer.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1227 (kernel/time/posix-timers.c:1227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1267 (kernel/time/posix-timers.c:1267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1245 (kernel/time/posix-timers.c:1245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1245 (kernel/time/posix-timers.c:1245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)