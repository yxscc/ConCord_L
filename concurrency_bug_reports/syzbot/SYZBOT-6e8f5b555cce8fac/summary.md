# SYZBOT-6e8f5b555cce8fac - Syzbot Bug Report

## Title
possible deadlock in __lock_task_sighand

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6e8f5b555cce8fac0423
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fd7d6de2241453fc7d042336d366a939a25bc5a9 (io_uring: don't recurse on tsk->sighand->siglock with signalfd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0ba9c9edcd152158a0e321a4c13ac1dfc571ff3d (io_uring: use TWA_SIGNAL for task_work uncondtionally)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1390 (kernel/signal.c:1390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1316 (kernel/signal.c:1316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1316 (kernel/signal.c:1316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n122 (kernel/sched/wait.c:122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1352 (kernel/signal.c:1352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n2391 (kernel/locking/lockdep.c:2391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n2432 (kernel/locking/lockdep.c:2432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n3202 (kernel/locking/lockdep.c:3202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n4426 (kernel/locking/lockdep.c:4426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n5005 (kernel/locking/lockdep.c:5005)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n110 (include/linux/spinlock_api_smp.h:110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n159 (kernel/locking/spinlock.c:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1390 (kernel/signal.c:1390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/signal.h?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n687 (include/linux/sched/signal.h:687)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n51 (kernel/task_work.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1765 (fs/io_uring.c:1765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n4589 (fs/io_uring.c:4589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n93 (kernel/sched/wait.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n123 (kernel/sched/wait.c:123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/signalfd.h?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n22 (include/linux/signalfd.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1163 (kernel/signal.c:1163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1333 (kernel/signal.c:1333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1672 (kernel/signal.c:1672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1679 (kernel/signal.c:1679)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n778 (arch/x86/mm/fault.c:778)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1257 (arch/x86/mm/fault.c:1257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1351 (arch/x86/mm/fault.c:1351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n1404 (arch/x86/mm/fault.c:1404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1#n538 (arch/x86/include/asm/idtentry.h:538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=3a00d3dfd4b68b208ecd5405e676d06c8ad6bb63 (3a00d3dfd4b6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=96d454cd2c1668010406ea4c28ab915bcbb747f4 (96d454cd2c16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2ac69819ba9e3d8d550bb5d2d2df74848e556812 (2ac69819ba9e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=abb3438d69fb6dd5baa4ae23eafbf5b87945eff1 (abb3438d69fb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b36c969764ab12faebb74711c942fa3e6eaf1e96 (b36c969764ab)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=3a00d3dfd4b68b208ecd5405e676d06c8ad6bb63 (3a00d3dfd4b6)