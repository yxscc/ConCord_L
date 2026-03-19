# SYZBOT-95d0b1326acf8564 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in shmem_alloc_page

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=95d0b1326acf856417eca99267e4e9befa170c26
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n117 (include/linux/mmap_lock.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1430 (mm/gup.c:1430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4947 (mm/page_alloc.c:4947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4991 (mm/page_alloc.c:4991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2240 (mm/mempolicy.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1563 (mm/shmem.c:1563)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1588 (mm/shmem.c:1588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1895 (mm/shmem.c:1895)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2116 (mm/shmem.c:2116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n3637 (mm/memory.c:3637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n3939 (mm/memory.c:3939)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4067 (mm/memory.c:4067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4318 (mm/memory.c:4318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4453 (mm/memory.c:4453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n4551 (mm/memory.c:4551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n850 (mm/gup.c:850)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1069 (mm/gup.c:1069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1402 (mm/gup.c:1402)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1450 (mm/gup.c:1450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2592 (include/linux/mm.h:2592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n524 (mm/util.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1638 (mm/mmap.c:1638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)