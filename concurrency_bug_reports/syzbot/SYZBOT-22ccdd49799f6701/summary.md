# SYZBOT-22ccdd49799f6701 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __alloc_file

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=22ccdd49799f67017a4fa05c2f916fec74dbb2b4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n197 (include/linux/sched/mm.h:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n497 (mm/slab.h:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2827 (mm/slub.c:2827)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2916 (mm/slub.c:2916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n2921 (mm/slub.c:2921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n676 (include/linux/slab.h:676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n101 (fs/file_table.c:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n150 (fs/file_table.c:150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n192 (fs/file_table.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n232 (fs/file_table.c:232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n412 (net/socket.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1583 (net/socket.c:1583)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1612 (net/socket.c:1612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1609 (net/socket.c:1609)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n1609 (net/socket.c:1609)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)