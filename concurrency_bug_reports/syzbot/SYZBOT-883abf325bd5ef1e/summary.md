# SYZBOT-883abf325bd5ef1e - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernel_execve

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=883abf325bd5ef1e0be052c873bbc63e608ee128
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n658 (fs/exec.c:658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n1965 (fs/exec.c:1965)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/umh.c?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n112 (kernel/umh.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=b7050b242430f3170e0b57f5f55136e44cb8dc66#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b7050b242430f3170e0b57f5f55136e44cb8dc66 (b7050b242430)