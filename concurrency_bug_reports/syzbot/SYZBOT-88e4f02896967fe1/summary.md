# SYZBOT-88e4f02896967fe1 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in get_timespec64

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=88e4f02896967fe1ab0d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n5067 (mm/memory.c:5067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/usercopy.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n13 (lib/usercopy.c:13)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/uaccess.h?id=4d7620341eda38573a73ab63c33423534fa38eb9#n192 (include/linux/uaccess.h:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/time.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n787 (kernel/time/time.c:787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n1257 (kernel/time/posix-timers.c:1257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n1245 (kernel/time/posix-timers.c:1245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/posix-timers.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n1245 (kernel/time/posix-timers.c:1245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4d7620341eda38573a73ab63c33423534fa38eb9#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4d7620341eda38573a73ab63c33423534fa38eb9 (4d7620341eda)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5e46d1b78a03d52306f21f77a4e4a144b6d31486 (5e46d1b78a03)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=23c498428c14e509d23d4b3922bf0c879ff16f54 (23c498428c14)