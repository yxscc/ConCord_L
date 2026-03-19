# SYZBOT-c4fdaefa9a3da13c - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in gc_worker

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c4fdaefa9a3da13ce432c720c2d20329d148e2be
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=614124bea77e452aa6df7a8714e8bc820b489922#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n617 (kernel/workqueue.c:617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n644 (kernel/workqueue.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2251 (kernel/workqueue.c:2251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_conntrack_core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1431 (net/netfilter/nf_conntrack_core.c:1431)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2276 (kernel/workqueue.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n2422 (kernel/workqueue.c:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=614124bea77e452aa6df7a8714e8bc820b489922#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=79a106fc6585979022012e65a1e45e3d2d28b77b (79a106fc6585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dbb5afad100a828c97e012c6106566d99f041db6 (dbb5afad100a)