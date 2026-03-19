# SYZBOT-73554e2258b7b8bf - Syzbot Bug Report

## Title
KCSAN: data-race in __io_uring_cancel / io_uring_try_cancel_requests

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=73554e2258b7b8bf0bbf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b16ef427adf31fb4f6522458d37b3fe21d6d03b8 (io_uring: fix data race to avoid potential NULL-deref)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n9042 (fs/io_uring.c:9042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n9136 (fs/io_uring.c:9136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/io_uring.h?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n16 (include/linux/io_uring.h:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n781 (kernel/exit.c:781)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n923 (kernel/exit.c:923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2835 (kernel/signal.c:2835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n789 (arch/x86/kernel/signal.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n147 (kernel/entry/common.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n171 (kernel/entry/common.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8911 (fs/io_uring.c:8911)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8933 (fs/io_uring.c:8933)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8736 (fs/io_uring.c:8736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2276 (kernel/workqueue.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2422 (kernel/workqueue.c:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae (97e5bf604b7a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3 (a050a6d2b7e8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4d7620341eda38573a73ab63c33423534fa38eb9 (4d7620341eda)