# SYZBOT-7caeaea49c2c8a59 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in percpu_ref_switch_to_percpu

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7caeaea49c2c8a591e3d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2faf852d1be8a4960d328492298da6448cca0279 (io_uring: cleanup fixed file data table references)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/percpu-refcount.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n314 (lib/percpu-refcount.c:314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n641 (mm/kasan/common.c:641)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n137 (mm/kasan/generic_report.c:137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/percpu-refcount.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n314 (lib/percpu-refcount.c:314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n5499 (fs/io_uring.c:5499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n2264 (kernel/workqueue.c:2264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n2410 (kernel/workqueue.c:2410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n255 (kernel/kthread.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n72 (mm/kasan/common.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n80 (mm/kasan/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n515 (mm/kasan/common.c:515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n488 (mm/kasan/common.c:488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n529 (mm/kasan/common.c:529)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n3656 (mm/slab.c:3656)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n3665 (mm/slab.c:3665)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n561 (include/linux/slab.h:561)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/slab.h?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n670 (include/linux/slab.h:670)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n5528 (fs/io_uring.c:5528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6875 (fs/io_uring.c:6875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6955 (fs/io_uring.c:6955)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6937 (fs/io_uring.c:6937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6937 (fs/io_uring.c:6937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n72 (mm/kasan/common.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n80 (mm/kasan/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n337 (mm/kasan/common.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n476 (mm/kasan/common.c:476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n485 (mm/kasan/common.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n3426 (mm/slab.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n3757 (mm/slab.c:3757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n5250 (fs/io_uring.c:5250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6229 (fs/io_uring.c:6229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6310 (fs/io_uring.c:6310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n6318 (fs/io_uring.c:6318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n313 (fs/file_table.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n164 (arch/x86/entry/common.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n195 (arch/x86/entry/common.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n278 (arch/x86/entry/common.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=754beeec1d9024eef0db8dc4be2636331dd413c6#n304 (arch/x86/entry/common.c:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=754beeec1d9024eef0db8dc4be2636331dd413c6 (754beeec1d90)