# SYZBOT-0e507d08417ca2d5 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernfs_iop_permission

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0e507d08417ca2d565bf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b854cc659dcb80f172cb35dbedc15d39d49c383f (ovl: avoid deadlock on directory ioctl)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=89bdfaf93d9157499c3a0d61f489df66f2dead7f (ovl: make ioctl() safe)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n7932 (kernel/sched/core.c:7932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n7932 (kernel/sched/core.c:7932)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n935 (kernel/locking/mutex.c:935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1103 (kernel/locking/mutex.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1118 (kernel/locking/mutex.c:1118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/inode.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n284 (fs/kernfs/inode.c:284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n398 (fs/namei.c:398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n463 (fs/namei.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1575 (fs/namei.c:1575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n2128 (fs/namei.c:2128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n3367 (fs/namei.c:3367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n3398 (fs/namei.c:3398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1172 (fs/open.c:1172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1188 (fs/open.c:1188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1196 (fs/open.c:1196)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1192 (fs/open.c:1192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n1192 (fs/open.c:1192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=6642d600b541b81931fb1ab0c041b0d68f77be7e#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6642d600b541b81931fb1ab0c041b0d68f77be7e (6642d600b541)