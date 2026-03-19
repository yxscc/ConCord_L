# SYZBOT-847f02ec20a6609a - Syzbot Bug Report

## Title
possible deadlock in io_flush_timeouts

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=847f02ec20a6609a328b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6af3f48bf6156a7f02e91aca64e2927c4bebda03 (io_uring: fix link traversal locking)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n374 (include/linux/spinlock.h:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n1587 (fs/io_uring.c:1587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n374 (include/linux/spinlock.h:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5702 (fs/io_uring.c:5702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n349 (include/linux/spinlock.h:349)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5701 (fs/io_uring.c:5701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n374 (include/linux/spinlock.h:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5702 (fs/io_uring.c:5702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n2956 (kernel/locking/lockdep.c:2956)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n2999 (kernel/locking/lockdep.c:2999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n3788 (kernel/locking/lockdep.c:3788)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5027 (kernel/locking/lockdep.c:5027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5637 (kernel/locking/lockdep.c:5637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n119 (include/linux/spinlock_api_smp.h:119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n170 (kernel/locking/spinlock.c:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n374 (include/linux/spinlock.h:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n1587 (fs/io_uring.c:1587)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n1618 (fs/io_uring.c:1618)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n1626 (fs/io_uring.c:1626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5684 (fs/io_uring.c:5684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n5709 (fs/io_uring.c:5709)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n9534 (fs/io_uring.c:9534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n9554 (fs/io_uring.c:9554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n189 (include/linux/tracehook.h:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n175 (kernel/entry/common.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n289 (kernel/entry/common.c:289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n300 (kernel/entry/common.c:300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5#n86 (arch/x86/entry/common.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5 (c5c17547b778)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5c17547b778975b3d83a73c8d84e8fb5ecf3ba5 (c5c17547b778)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a4849f6000e29235a2707f22e39da6b897bb9543 (a4849f6000e2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a4849f6000e29235a2707f22e39da6b897bb9543 (a4849f6000e2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a4849f6000e29235a2707f22e39da6b897bb9543 (a4849f6000e2)