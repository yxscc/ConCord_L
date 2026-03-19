# SYZBOT-ea4c8fd177a47338 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __xas_nomem (2)

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=ea4c8fd177a47338881a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0d519bb0de3bf0ac9e6f401d4910fc119062d7be (brd: fix sleeping function called from invalid context in brd_insert_page())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/./include/linux/sched/mm.h?id=86731a2a651e58953fc949573895f2fa6d456841#n321 (./include/linux/sched/mm.h:321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rcupdate.h?id=86731a2a651e58953fc949573895f2fa6d456841#n341 (include/linux/rcupdate.h:341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/rcupdate.h?id=86731a2a651e58953fc949573895f2fa6d456841#n871 (include/linux/rcupdate.h:871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n65 (drivers/block/brd.c:65)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n121 (drivers/block/brd.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n191 (drivers/block/brd.c:191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=86731a2a651e58953fc949573895f2fa6d456841#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=86731a2a651e58953fc949573895f2fa6d456841#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=86731a2a651e58953fc949573895f2fa6d456841#n8800 (kernel/sched/core.c:8800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=86731a2a651e58953fc949573895f2fa6d456841#n321 (include/linux/sched/mm.h:321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sched/mm.h?id=86731a2a651e58953fc949573895f2fa6d456841#n316 (include/linux/sched/mm.h:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=86731a2a651e58953fc949573895f2fa6d456841#n4099 (mm/slub.c:4099)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=86731a2a651e58953fc949573895f2fa6d456841#n4177 (mm/slub.c:4177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=86731a2a651e58953fc949573895f2fa6d456841#n4216 (mm/slub.c:4216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/xarray.c?id=86731a2a651e58953fc949573895f2fa6d456841#n341 (lib/xarray.c:341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/xarray.c?id=86731a2a651e58953fc949573895f2fa6d456841#n1786 (lib/xarray.c:1786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/xarray.c?id=86731a2a651e58953fc949573895f2fa6d456841#n1766 (lib/xarray.c:1766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n72 (drivers/block/brd.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n121 (drivers/block/brd.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/brd.c?id=86731a2a651e58953fc949573895f2fa6d456841#n191 (drivers/block/brd.c:191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=86731a2a651e58953fc949573895f2fa6d456841#n644 (block/blk-core.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=86731a2a651e58953fc949573895f2fa6d456841#n690 (block/blk-core.c:690)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=86731a2a651e58953fc949573895f2fa6d456841#n753 (block/blk-core.c:753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=86731a2a651e58953fc949573895f2fa6d456841#n874 (block/blk-core.c:874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/fops.c?id=86731a2a651e58953fc949573895f2fa6d456841#n257 (block/fops.c:257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/fops.c?id=86731a2a651e58953fc949573895f2fa6d456841#n433 (block/fops.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/fops.c?id=86731a2a651e58953fc949573895f2fa6d456841#n701 (block/fops.c:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/fops.c?id=86731a2a651e58953fc949573895f2fa6d456841#n768 (block/fops.c:768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=86731a2a651e58953fc949573895f2fa6d456841#n827 (fs/read_write.c:827)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=86731a2a651e58953fc949573895f2fa6d456841#n1057 (fs/read_write.c:1057)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=86731a2a651e58953fc949573895f2fa6d456841#n1103 (fs/read_write.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_32.c?id=86731a2a651e58953fc949573895f2fa6d456841#n83 (arch/x86/entry/syscall_32.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_32.c?id=86731a2a651e58953fc949573895f2fa6d456841#n306 (arch/x86/entry/syscall_32.c:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_32.c?id=86731a2a651e58953fc949573895f2fa6d456841#n331 (arch/x86/entry/syscall_32.c:331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=86731a2a651e58953fc949573895f2fa6d456841 (86731a2a651e)