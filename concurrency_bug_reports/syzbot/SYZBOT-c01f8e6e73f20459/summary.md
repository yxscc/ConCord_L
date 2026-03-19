# SYZBOT-c01f8e6e73f20459 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __bio_release_pages (2)

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c01f8e6e73f20459912e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90449f2d1e1f020835cba5417234636937dd657e (scsi: sg: Do not sleep in atomic context)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/./include/linux/pagemap.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n1139 (./include/linux/pagemap.h:1139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n3239 (kernel/workqueue.c:3239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/scsi/sg.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n2208 (drivers/scsi/sg.c:2208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n159 (include/linux/spinlock_api_smp.h:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n202 (kernel/locking/spinlock.c:202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rwlock_api_smp.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n184 (include/linux/rwlock_api_smp.h:184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n318 (kernel/locking/spinlock.c:318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bottom_half.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n33 (include/linux/bottom_half.h:33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipvs/ip_vs_ctl.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n210 (net/netfilter/ipvs/ip_vs_ctl.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bottom_half.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n20 (include/linux/bottom_half.h:20)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipvs/ip_vs_ctl.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n112 (net/netfilter/ipvs/ip_vs_ctl.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n8927 (kernel/sched/core.c:8927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/pagemap.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n1139 (include/linux/pagemap.h:1139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/bio.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n1147 (block/bio.c:1147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bio.h?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n472 (include/linux/bio.h:472)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-map.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n639 (block/blk-map.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/scsi/sg.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n1835 (drivers/scsi/sg.c:1835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/scsi/sg.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n2211 (drivers/scsi/sg.c:2211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n3263 (kernel/workqueue.c:3263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n3346 (kernel/workqueue.c:3346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n3427 (kernel/workqueue.c:3427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n463 (kernel/kthread.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n158 (arch/x86/kernel/process.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e9a6fb0bcdd7609be6969112f3fbfcce3b1d4a7c (e9a6fb0bcdd7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7bb4d6512545a792a6cd8d6c8be5718920b9b11a (7bb4d6512545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7bb4d6512545a792a6cd8d6c8be5718920b9b11a (7bb4d6512545)