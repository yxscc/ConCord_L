# SYZBOT-98704a51af8e3d94 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __kmalloc

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=98704a51af8e3d9425a9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b27a939e8376a3f1ed09b9c33ef44d20f18ec3d0 (ceph: canonicalize server path in place)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4fbc0c711b2464ee1551850b85002faae0b775d5 (ceph: remove the extra slashes in the server path)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n565 (mm/slab.h:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n338 (include/linux/spinlock.h:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n521 (fs/super.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n338 (include/linux/spinlock.h:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n521 (fs/super.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n6800 (kernel/sched/core.c:6800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n6753 (kernel/sched/core.c:6753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.h?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n565 (mm/slab.h:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3306 (mm/slab.c:3306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3654 (mm/slab.c:3654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3665 (mm/slab.c:3665)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n560 (include/linux/slab.h:560)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ceph/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n489 (fs/ceph/super.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ceph/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n476 (fs/ceph/super.c:476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ceph/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n547 (fs/ceph/super.c:547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ceph/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n1046 (fs/ceph/super.c:1046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n524 (fs/super.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ceph/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n1121 (fs/ceph/super.c:1121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n1547 (fs/super.c:1547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n2822 (fs/namespace.c:2822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3107 (fs/namespace.c:3107)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3316 (fs/namespace.c:3316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3293 (fs/namespace.c:3293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n3293 (fs/namespace.c:3293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bb6d3fb354c5ee8d6bde2d576eb7220ea09862b9 (bb6d3fb354c5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=90568ecf561540fa330511e21fcd823b0c3829c6 (90568ecf5615)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0bf999f9c5e74c7ecf9dafb527146601e5c848b9 (0bf999f9c5e7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0bf999f9c5e74c7ecf9dafb527146601e5c848b9 (0bf999f9c5e7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=90568ecf561540fa330511e21fcd823b0c3829c6 (90568ecf5615)