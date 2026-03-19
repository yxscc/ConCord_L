# SYZBOT-996f91b6ec3812c4 - Syzbot Bug Report

## Title
possible deadlock in __io_queue_deferred

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=996f91b6ec3812c48042
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7271ef3a93a832180068c7aade3f130b7f39b17e (io_uring: fix recursive completion locking on oveflow flush)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n379 (include/linux/spinlock.h:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n5928 (fs/io_uring.c:5928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1192 (fs/io_uring.c:1192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1237 (fs/io_uring.c:1237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1333 (fs/io_uring.c:1333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1333 (fs/io_uring.c:1333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n2391 (kernel/locking/lockdep.c:2391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n2432 (kernel/locking/lockdep.c:2432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n3202 (kernel/locking/lockdep.c:3202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n4426 (kernel/locking/lockdep.c:4426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n5005 (kernel/locking/lockdep.c:5005)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n128 (include/linux/spinlock_api_smp.h:128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n167 (kernel/locking/spinlock.c:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n379 (include/linux/spinlock.h:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n5928 (fs/io_uring.c:5928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1192 (fs/io_uring.c:1192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1237 (fs/io_uring.c:1237)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n1359 (fs/io_uring.c:1359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n7808 (fs/io_uring.c:7808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n7829 (fs/io_uring.c:7829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n135 (kernel/task_work.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/task_work.h?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n25 (include/linux/task_work.h:25)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n806 (kernel/exit.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n903 (kernel/exit.c:903)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n914 (kernel/exit.c:914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n912 (kernel/exit.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n912 (kernel/exit.c:912)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e (449dc8c97089)