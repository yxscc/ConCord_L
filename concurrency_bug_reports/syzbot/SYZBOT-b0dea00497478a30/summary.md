# SYZBOT-b0dea00497478a30 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in shrink_page_list

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b0dea00497478a303b79bef8ee28c1bea0bc0a51
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n5396 (mm/page_alloc.c:5396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n1288 (mm/vmscan.c:1288)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n2145 (mm/vmscan.c:2145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n2367 (mm/vmscan.c:2367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n2662 (mm/vmscan.c:2662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n2850 (mm/vmscan.c:2850)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n2967 (mm/vmscan.c:2967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n3710 (mm/vmscan.c:3710)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n3868 (mm/vmscan.c:3868)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n4125 (mm/vmscan.c:4125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=6efb943b8616ec53a5e444193dccf1af9ad627b5#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6efb943b8616ec53a5e444193dccf1af9ad627b5 (6efb943b8616)