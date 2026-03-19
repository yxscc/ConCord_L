# SYZBOT-e45919db2eab5e83 - Syzbot Bug Report

## Title
upstream test error: BUG: sleeping function called from invalid context in stack_depot_save

- **Crash Type**: upstream test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e45919db2eab5e837646
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=187ad460b8413e863c951998cb321a117a717868 (mm/page_alloc: avoid page allocator recursion with pagesets.lock held)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n5167 (mm/page_alloc.c:5167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2064 (kernel/fork.c:2064)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2065 (kernel/fork.c:2065)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n105 (lib/dump_stack.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n9154 (kernel/sched/core.c:9154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n5167 (mm/page_alloc.c:5167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n5363 (mm/page_alloc.c:5363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/stackdepot.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n303 (lib/stackdepot.c:303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_owner.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n120 (mm/page_owner.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_owner.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n181 (mm/page_owner.c:181)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2433 (mm/page_alloc.c:2433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n5301 (mm/page_alloc.c:5301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/gfp.h?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n557 (include/linux/gfp.h:557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2793 (mm/vmalloc.c:2793)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2863 (mm/vmalloc.c:2863)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2966 (mm/vmalloc.c:2966)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3015 (mm/vmalloc.c:3015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3085 (mm/vmalloc.c:3085)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/n_tty.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1848 (drivers/tty/n_tty.c:1848)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_ldisc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n449 (drivers/tty/tty_ldisc.c:449)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_ldisc.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n766 (drivers/tty/tty_ldisc.c:766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_io.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1453 (drivers/tty/tty_io.c:1453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_io.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2098 (drivers/tty/tty_io.c:2098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/tty/tty_io.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n2146 (drivers/tty/tty_io.c:2146)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/char_dev.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n414 (fs/char_dev.c:414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n826 (fs/open.c:826)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3374 (fs/namei.c:3374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3507 (fs/namei.c:3507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n3534 (fs/namei.c:3534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1204 (fs/open.c:1204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1220 (fs/open.c:1220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1236 (fs/open.c:1236)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1231 (fs/open.c:1231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n1231 (fs/open.c:1231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e73f0f0ee7541171d89f2e2491130c7771ba58d3 (e73f0f0ee754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3dbdb38e286903ec220aaf1fb29a8d94297da246 (3dbdb38e2869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dbe69e43372212527abf48609aba7fc39a6daa27 (dbe69e433722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=40226a3d96ef8ab8980f032681c8bfd46d63874e (40226a3d96ef)