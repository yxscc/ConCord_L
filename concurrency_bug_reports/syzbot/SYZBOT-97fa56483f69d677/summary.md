# SYZBOT-97fa56483f69d677 - Syzbot Bug Report

## Title
possible deadlock in io_uring_register

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=97fa56483f69d677969f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=009ad9f0c6eed0caa7943bc46aa1ae2cb8c382fb (io_uring: drop ctx->uring_lock before acquiring sqd->lock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10553 (fs/io_uring.c:10553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10759 (fs/io_uring.c:10759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10794 (fs/io_uring.c:10794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10793 (fs/io_uring.c:10793)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n596 (kernel/locking/mutex.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n729 (kernel/locking/mutex.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n7293 (fs/io_uring.c:7293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n7370 (fs/io_uring.c:7370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=926de8c4326c14fcf35f1de142019043597a4fac#n295 (arch/x86/entry/entry_64.S:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3051 (kernel/locking/lockdep.c:3051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3174 (kernel/locking/lockdep.c:3174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3789 (kernel/locking/lockdep.c:3789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5015 (kernel/locking/lockdep.c:5015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5625 (kernel/locking/lockdep.c:5625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5590 (kernel/locking/lockdep.c:5590)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n596 (kernel/locking/mutex.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n729 (kernel/locking/mutex.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10553 (fs/io_uring.c:10553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10759 (fs/io_uring.c:10759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10794 (fs/io_uring.c:10794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10793 (fs/io_uring.c:10793)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n2131 (kernel/locking/lockdep.c:2131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3051 (kernel/locking/lockdep.c:3051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3174 (kernel/locking/lockdep.c:3174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n3789 (kernel/locking/lockdep.c:3789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5015 (kernel/locking/lockdep.c:5015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5625 (kernel/locking/lockdep.c:5625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n5590 (kernel/locking/lockdep.c:5590)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n596 (kernel/locking/mutex.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n729 (kernel/locking/mutex.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10553 (fs/io_uring.c:10553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10759 (fs/io_uring.c:10759)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/io_uring.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n10794 (fs/io_uring.c:10794)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=926de8c4326c14fcf35f1de142019043597a4fac#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=926de8c4326c14fcf35f1de142019043597a4fac (926de8c4326c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf9f243f23e6623f310ba03fbb14e10ec3a61290 (bf9f243f23e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf9f243f23e6623f310ba03fbb14e10ec3a61290 (bf9f243f23e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf9f243f23e6623f310ba03fbb14e10ec3a61290 (bf9f243f23e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf9f243f23e6623f310ba03fbb14e10ec3a61290 (bf9f243f23e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a3fa7a101dcff93791d1b1bdb3affcad1410c8c1 (a3fa7a101dcf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a3fa7a101dcff93791d1b1bdb3affcad1410c8c1 (a3fa7a101dcf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2d338201d5311bcd79d42f66df4cecbcbc5f4f2c (2d338201d531)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2d338201d5311bcd79d42f66df4cecbcbc5f4f2c (2d338201d531)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=730bf31b8fc8e94f3d2d58aaee5f07e5f1f8146f (730bf31b8fc8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0f4b9289bad354b606190a4cd54d5222b4e41d98 (0f4b9289bad3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ac08b1c68d1b1ed3cebb218fc3ea2c07484eb07d (ac08b1c68d1b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ac08b1c68d1b1ed3cebb218fc3ea2c07484eb07d (ac08b1c68d1b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a2b28235335fee2586b4bd16448fb59ed6c80eef (a2b28235335f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a2b28235335fee2586b4bd16448fb59ed6c80eef (a2b28235335f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=999569d59a0aa2509ae4a67ecc266c1134e37e7b (999569d59a0a)