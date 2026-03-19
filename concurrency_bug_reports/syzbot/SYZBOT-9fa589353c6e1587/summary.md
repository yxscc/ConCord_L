# SYZBOT-9fa589353c6e1587 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernfs_iop_get_link

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9fa589353c6e1587c6b3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n201 (include/linux/sched/mm.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n497 (mm/slab.h:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2834 (mm/slub.c:2834)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2921 (mm/slub.c:2921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2938 (mm/slub.c:2938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n556 (include/linux/slab.h:556)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n686 (include/linux/slab.h:686)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/symlink.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n135 (fs/kernfs/symlink.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/symlink.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n126 (fs/kernfs/symlink.c:126)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1741 (fs/namei.c:1741)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1798 (fs/namei.c:1798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n3308 (fs/namei.c:3308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n3491 (fs/namei.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n3521 (fs/namei.c:3521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1187 (fs/open.c:1187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1203 (fs/open.c:1203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1211 (fs/open.c:1211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1207 (fs/open.c:1207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1207 (fs/open.c:1207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)