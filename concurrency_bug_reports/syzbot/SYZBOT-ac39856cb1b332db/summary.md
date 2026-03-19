# SYZBOT-ac39856cb1b332db - Syzbot Bug Report

## Title
possible deadlock in io_sq_thread_finish

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: unreliable

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=ac39856cb1b332dbbdda
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f4e61f0c9add3b00bd5f2df3c814d688849b8707 (x86/kvm: Fix broken irq restoration in kvm_wait)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a4dec04c7ff4307973ba502ce7b27330d9fe04b7 (Merge tag 'dma-mapping-5.12' of git://git.infradead.org/users/hch/dma-mapping)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f4e61f0c9add3b00bd5f2df3c814d688849b8707 (x86/kvm: Fix broken irq restoration in kvm_wait)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7099 (fs/io_uring.c:7099)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7115 (fs/io_uring.c:7115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7139 (fs/io_uring.c:7139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7088 (fs/io_uring.c:7088)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7082 (fs/io_uring.c:7082)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n616 (kernel/workqueue.c:616)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n643 (kernel/workqueue.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2246 (kernel/workqueue.c:2246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2250 (kernel/workqueue.c:2250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7088 (fs/io_uring.c:7088)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7082 (fs/io_uring.c:7082)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2829 (kernel/locking/lockdep.c:2829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2872 (kernel/locking/lockdep.c:2872)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n3661 (kernel/locking/lockdep.c:3661)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n4900 (kernel/locking/lockdep.c:4900)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n5510 (kernel/locking/lockdep.c:5510)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n5475 (kernel/locking/lockdep.c:5475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n946 (kernel/locking/mutex.c:946)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n1093 (kernel/locking/mutex.c:1093)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7099 (fs/io_uring.c:7099)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7115 (fs/io_uring.c:7115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n7139 (fs/io_uring.c:7139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n8408 (fs/io_uring.c:8408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n8539 (fs/io_uring.c:8539)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2275 (kernel/workqueue.c:2275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n2421 (kernel/workqueue.c:2421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n292 (kernel/kthread.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32 (144c79ef3353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32 (144c79ef3353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=144c79ef33536b4ecb4951e07dbc1f2b7fa99d32 (144c79ef3353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a38fd8748464831584a19438cbb3082b5a2dab15 (a38fd8748464)