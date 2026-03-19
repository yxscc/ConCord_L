# SYZBOT-74e26792073d009a - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in proc_alloc_inode

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=74e26792073d009a3f95bb1e6e58c2bf07a6e94b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3274 (fs/namei.c:3274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3491 (fs/namei.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n784 (include/linux/fs.h:784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3284 (fs/namei.c:3284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3491 (fs/namei.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n201 (include/linux/sched/mm.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n497 (mm/slab.h:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n2835 (mm/slub.c:2835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n2922 (mm/slub.c:2922)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n2927 (mm/slub.c:2927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/inode.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n69 (fs/proc/inode.c:69)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n233 (fs/inode.c:233)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n934 (fs/inode.c:934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n963 (fs/inode.c:963)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/base.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1892 (fs/proc/base.c:1892)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/base.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n2605 (fs/proc/base.c:2605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/base.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n2641 (fs/proc/base.c:2641)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3193 (fs/namei.c:3193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3285 (fs/namei.c:3285)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3491 (fs/namei.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n3521 (fs/namei.c:3521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1187 (fs/open.c:1187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1203 (fs/open.c:1203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1219 (fs/open.c:1219)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1214 (fs/open.c:1214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n1214 (fs/open.c:1214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539 (cba5e97280f5)