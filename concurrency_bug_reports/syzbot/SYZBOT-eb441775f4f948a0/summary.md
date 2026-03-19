# SYZBOT-eb441775f4f948a0 - Syzbot Bug Report

## Title
KCSAN: data-race in io_waitid_complete / io_waitid_wait

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=eb441775f4f948a0902f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b994ace83a2bc7699420f6a4c6b860c8da133159 (io_uring/waitid: fix KCSAN warning on io_waitid->head)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/waitid.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n121 (io_uring/waitid.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/waitid.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n138 (io_uring/waitid.c:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/waitid.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n162 (io_uring/waitid.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/cancel.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n365 (io_uring/cancel.c:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/waitid.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n176 (io_uring/waitid.c:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/cancel.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n555 (io_uring/cancel.c:555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n3010 (io_uring/io_uring.c:3010)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n3257 (kernel/workqueue.c:3257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n3340 (kernel/workqueue.c:3340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n3421 (kernel/workqueue.c:3421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n463 (kernel/kthread.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n158 (arch/x86/kernel/process.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n246 (arch/x86/entry/entry_64.S:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/waitid.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n249 (io_uring/waitid.c:249)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n108 (kernel/sched/wait.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n125 (kernel/sched/wait.c:125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/wait.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n192 (kernel/sched/wait.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n1613 (kernel/exit.c:1613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n2260 (kernel/signal.c:2260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n758 (kernel/exit.c:758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n983 (kernel/exit.c:983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n1079 (kernel/exit.c:1079)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n1077 (kernel/exit.c:1077)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n1077 (kernel/exit.c:1077)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n61 (arch/x86/include/generated/asm/syscalls_64.h:61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f0b9d8eb98dfee8d00419aa07543bdc2c1a44fb1 (f0b9d8eb98df)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3f0e9c8cefa913dd9bd1d79b9a68896ea130f106 (3f0e9c8cefa9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ccd1cdca5cd433c8a5dff78b69a79b31d9b77ee1 (ccd1cdca5cd4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ea1013c1539270e372fc99854bc6e4d94eaeff66 (ea1013c15392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=40fbbd64bba6c6e7a72885d2f59b6a3be9991eeb (40fbbd64bba6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d358e5254674b70f34c847715ca509e46eb81e6f (d358e5254674)