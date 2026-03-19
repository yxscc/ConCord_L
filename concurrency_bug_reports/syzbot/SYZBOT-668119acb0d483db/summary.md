# SYZBOT-668119acb0d483db - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in populate_vma_page_range

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=668119acb0d483db210a6eeea4e94f0710cd2dd8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=b90e90f40b4ff23c753126008bf4713a42353af6#n117 (include/linux/mmap_lock.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n1488 (mm/gup.c:1488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n1123 (mm/gup.c:1123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n1460 (mm/gup.c:1460)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n1508 (mm/gup.c:1508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=b90e90f40b4ff23c753126008bf4713a42353af6#n2621 (include/linux/mm.h:2621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n798 (mm/mlock.c:798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n78 (arch/x86/entry/common.c:78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n143 (arch/x86/entry/common.c:143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b90e90f40b4ff23c753126008bf4713a42353af6#n168 (arch/x86/entry/common.c:168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b90e90f40b4ff23c753126008bf4713a42353af6 (b90e90f40b4f)