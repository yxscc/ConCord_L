# SYZBOT-d7ecd4dc3e2f4248 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in count (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=d7ecd4dc3e2f42484283292185c85b2c66db6000
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n5067 (mm/memory.c:5067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n421 (fs/exec.c:421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n436 (fs/exec.c:436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n1897 (fs/exec.c:1897)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n1987 (fs/exec.c:1987)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n2063 (fs/exec.c:2063)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n2058 (fs/exec.c:2058)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/exec.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n2058 (fs/exec.c:2058)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=79a106fc6585979022012e65a1e45e3d2d28b77b#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=79a106fc6585979022012e65a1e45e3d2d28b77b (79a106fc6585)