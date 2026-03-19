# SYZBOT-fd4a1db4ce9bab76 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernfs_fop_read_iter

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=fd4a1db4ce9bab7678f7abd46fd900c112acf420
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n961 (fs/file.c:961)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n928 (kernel/locking/mutex.c:928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n1096 (kernel/locking/mutex.c:1096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n203 (fs/kernfs/file.c:203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n242 (fs/kernfs/file.c:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n1971 (include/linux/fs.h:1971)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n415 (fs/read_write.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n496 (fs/read_write.c:496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n634 (fs/read_write.c:634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d19cc4bfbff1ae72c3505a00fb8ce0d3fa519e6c (d19cc4bfbff1)