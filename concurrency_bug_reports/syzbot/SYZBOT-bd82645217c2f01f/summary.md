# SYZBOT-bd82645217c2f01f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in rmap_walk_file

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=bd82645217c2f01fde4fe3f39f5f6fe5f391b252
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n5396 (mm/page_alloc.c:5396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n1352 (kernel/locking/rwsem.c:1352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n509 (include/linux/fs.h:509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n1926 (mm/rmap.c:1926)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n1954 (mm/rmap.c:1954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n895 (mm/rmap.c:895)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n1187 (mm/vmscan.c:1187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n1416 (mm/vmscan.c:1416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n2145 (mm/vmscan.c:2145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n2367 (mm/vmscan.c:2367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n2662 (mm/vmscan.c:2662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n2850 (mm/vmscan.c:2850)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n2967 (mm/vmscan.c:2967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n3710 (mm/vmscan.c:3710)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n3868 (mm/vmscan.c:3868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n4125 (mm/vmscan.c:4125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c06a2ba62fc401b7aaefd23f5d0bc06d2457ccc1 (c06a2ba62fc4)