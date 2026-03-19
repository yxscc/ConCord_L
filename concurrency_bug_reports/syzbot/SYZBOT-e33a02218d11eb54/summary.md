# SYZBOT-e33a02218d11eb54 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in validate_mm

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e33a02218d11eb5408130d484f499758130477f3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n87 (include/linux/mmap_lock.h:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n517 (mm/util.c:517)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1352 (kernel/locking/rwsem.c:1352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rmap.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n129 (include/linux/rmap.h:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n406 (mm/mmap.c:406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1864 (mm/mmap.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1587 (mm/mmap.c:1587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n519 (mm/util.c:519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1638 (mm/mmap.c:1638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)