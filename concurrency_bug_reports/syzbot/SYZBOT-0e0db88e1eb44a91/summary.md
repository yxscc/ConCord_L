# SYZBOT-0e0db88e1eb44a91 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in __proc_create

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0e0db88e1eb44a91ae8d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1d0e850a49a5b56f8f3cb51e74a11e2fedb96be6 (afs: Fix cell removal)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/string.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n544 (lib/string.c:544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/string.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n544 (lib/string.c:544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/generic.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n399 (fs/proc/generic.c:399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/generic.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n482 (fs/proc/generic.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/proc_fs.h?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n201 (include/linux/proc_fs.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/proc.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n620 (fs/afs/proc.c:620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/cell.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n615 (fs/afs/cell.c:615)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/cell.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n697 (fs/afs/cell.c:697)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2331 (kernel/workqueue.c:2331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2417 (kernel/workqueue.c:2417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/aoe/aoecmd.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n1234 (drivers/block/aoe/aoecmd.c:1234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3655 (mm/slab.c:3655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3664 (mm/slab.c:3664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n559 (include/linux/slab.h:559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/cell.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n157 (fs/afs/cell.c:157)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/cell.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n262 (fs/afs/cell.c:262)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/super.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n290 (fs/afs/super.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/super.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n326 (fs/afs/super.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_context.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n117 (fs/fs_context.c:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_context.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n161 (fs/fs_context.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_context.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n201 (fs/fs_context.c:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2871 (fs/namespace.c:2871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3192 (fs/namespace.c:3192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3205 (fs/namespace.c:3205)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3413 (fs/namespace.c:3413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3390 (fs/namespace.c:3390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/afs/cell.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n500 (fs/afs/cell.c:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2430 (kernel/rcu/tree.c:2430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n2658 (kernel/rcu/tree.c:2658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6#n298 (kernel/softirq.c:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7c7ec3226f5f33f9c050d85ec20f18419c622ad6 (7c7ec3226f5f)