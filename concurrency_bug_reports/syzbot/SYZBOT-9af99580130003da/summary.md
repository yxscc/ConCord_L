# SYZBOT-9af99580130003da - Syzbot Bug Report

## Title
KASAN: use-after-free Read in io_wqe_worker

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9af99580130003da82b1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c4068bf898ddaef791049a366828d9b84b467bda (io-wq: fix use-after-free in io_wq_worker_running)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n4311 (kernel/locking/lockdep.c:4311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n4311 (kernel/locking/lockdep.c:4311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n5029 (kernel/locking/lockdep.c:5029)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n128 (include/linux/spinlock_api_smp.h:128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n167 (kernel/locking/spinlock.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n379 (include/linux/spinlock.h:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n589 (fs/io-wq.c:589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/aoe/aoecmd.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n1234 (drivers/block/aoe/aoecmd.c:1234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n3594 (mm/slab.c:3594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n572 (include/linux/slab.h:572)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n677 (include/linux/slab.h:677)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n1064 (fs/io-wq.c:1064)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n7432 (fs/io_uring.c:7432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n7504 (fs/io_uring.c:7504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n8625 (fs/io_uring.c:8625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n8694 (fs/io_uring.c:8694)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n8700 (fs/io_uring.c:8700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n8697 (fs/io_uring.c:8697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n1138 (fs/io-wq.c:1138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io-wq.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n1146 (fs/io-wq.c:1146)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n6836 (fs/io_uring.c:6836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n7870 (fs/io_uring.c:7870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n7954 (fs/io_uring.c:7954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/aoe/aoecmd.c?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n1234 (drivers/block/aoe/aoecmd.c:1234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=98477740630f270aecf648f1d6a9dbc6027d4ff1#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=98477740630f270aecf648f1d6a9dbc6027d4ff1 (98477740630f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a1bffa48745afbb54cb4f873bba783b2ae8be042 (a1bffa48745a)