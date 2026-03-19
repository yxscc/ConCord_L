# SYZBOT-c26b2cb5301be7de - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernfs_iop_getattr

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c26b2cb5301be7de9efc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n928 (kernel/locking/mutex.c:928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n1096 (kernel/locking/mutex.c:1096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n1111 (kernel/locking/mutex.c:1111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/inode.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n194 (fs/kernfs/inode.c:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n134 (fs/stat.c:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n199 (fs/stat.c:199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n217 (fs/stat.c:217)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n3384 (include/linux/fs.h:3384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n372 (fs/stat.c:372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n366 (fs/stat.c:366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n366 (fs/stat.c:366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9 (d72cd4ad4174)