# SYZBOT-6e5bd9c2b785da80 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __fput

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6e5bd9c2b785da80b24fc97973161e2ab4f4dff9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n264 (fs/file_table.c:264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n189 (include/linux/tracehook.h:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n174 (kernel/entry/common.c:174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3 (a050a6d2b7e8)