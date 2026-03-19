# SYZBOT-3c750be01dab672c - Syzbot Bug Report

## Title
KCSAN: data-race in io_sq_thread / io_uring_try_cancel_requests (12)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3c750be01dab672c513d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a13030fd194c88961be4679f87a1380f1bda0ebe (io_uring: simplify the SQPOLL thread check when cancelling requests)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/sqpoll.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n378 (io_uring/sqpoll.c:378)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=eea6e4b4dfb8859446177c32961c96726d0117be#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n3099 (io_uring/io_uring.c:3099)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n2901 (io_uring/io_uring.c:2901)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n3229 (kernel/workqueue.c:3229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n3310 (kernel/workqueue.c:3310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n3391 (kernel/workqueue.c:3391)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=eea6e4b4dfb8859446177c32961c96726d0117be#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=eea6e4b4dfb8859446177c32961c96726d0117be#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=eea6e4b4dfb8859446177c32961c96726d0117be (eea6e4b4dfb8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9b2ffa6148b1e4468d08f7e0e7e371c43cac9ffe (9b2ffa6148b1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fac04efc5c793dccbd07e2d59af9f90b7fc0dca4 (fac04efc5c79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=62b5a46999c74497fe10eabd7d19701c505b23e3 (62b5a46999c7)