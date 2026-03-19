# SYZBOT-9d46305e76057f30 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in io_uring_setup (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9d46305e76057f30c74e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d1719f70d0a5b83b12786a7dbc5b9fe396469016 (io_uring: don't touch 'ctx' after installing file descriptor)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n7397 (fs/io_uring.c:7397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8369 (fs/io_uring.c:8369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8400 (fs/io_uring.c:8400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n7397 (fs/io_uring.c:7397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8369 (fs/io_uring.c:8369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8400 (fs/io_uring.c:8400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n461 (mm/kasan/common.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n3550 (mm/slab.c:3550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=04b4571786305a76ad81757bbec78eb16a5de582#n554 (include/linux/slab.h:554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=04b4571786305a76ad81757bbec78eb16a5de582#n666 (include/linux/slab.h:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n1042 (fs/io_uring.c:1042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8313 (fs/io_uring.c:8313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n8400 (fs/io_uring.c:8400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n56 (mm/kasan/common.c:56)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n355 (mm/kasan/generic.c:355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n422 (mm/kasan/common.c:422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n3418 (mm/slab.c:3418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n3756 (mm/slab.c:3756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n292 (kernel/kthread.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=04b4571786305a76ad81757bbec78eb16a5de582#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n48 (mm/kasan/common.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n346 (mm/kasan/generic.c:346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n2883 (kernel/rcu/tree.c:2883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n2957 (kernel/rcu/tree.c:2957)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/percpu-refcount.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n192 (lib/percpu-refcount.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/percpu-refcount.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n237 (lib/percpu-refcount.c:237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/percpu-refcount.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n350 (lib/percpu-refcount.c:350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/percpu-refcount.h?id=04b4571786305a76ad81757bbec78eb16a5de582#n136 (include/linux/percpu-refcount.h:136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n7799 (fs/io_uring.c:7799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/io_uring.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n7831 (fs/io_uring.c:7831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/file_table.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/task_work.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n135 (kernel/task_work.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/tracehook.h?id=04b4571786305a76ad81757bbec78eb16a5de582#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n139 (kernel/entry/common.c:139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n166 (kernel/entry/common.c:166)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/entry/common.c?id=04b4571786305a76ad81757bbec78eb16a5de582#n241 (kernel/entry/common.c:241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=04b4571786305a76ad81757bbec78eb16a5de582 (04b457178630)