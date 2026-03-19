# SYZBOT-3ef5c0d1a5cb0b21 - Syzbot Bug Report

## Title
possible deadlock in ovl_copy_up_start

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3ef5c0d1a5cb0b21e6be
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6cd078702f2f33cb6b19a682de3e9184112f1a46 (ovl: fix recursive oi->lock in ovl_link())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n528 (fs/overlayfs/util.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n771 (fs/overlayfs/util.c:771)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=bd6bf7c10484f026505814b690104cdef27ed460#n1566 (include/linux/fs.h:1566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n360 (fs/namespace.c:360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=bd6bf7c10484f026505814b690104cdef27ed460#n773 (include/linux/fs.h:773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n3635 (fs/namei.c:3635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=bd6bf7c10484f026505814b690104cdef27ed460#n738 (include/linux/fs.h:738)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4232 (fs/namei.c:4232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=bd6bf7c10484f026505814b690104cdef27ed460#n1566 (include/linux/fs.h:1566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n360 (fs/namespace.c:360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n771 (fs/overlayfs/util.c:771)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n1761 (kernel/locking/lockdep.c:1761)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n1805 (kernel/locking/lockdep.c:1805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n2331 (kernel/locking/lockdep.c:2331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n3341 (kernel/locking/lockdep.c:3341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n3844 (kernel/locking/lockdep.c:3844)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n925 (kernel/locking/mutex.c:925)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n1072 (kernel/locking/mutex.c:1072)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n1109 (kernel/locking/mutex.c:1109)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n528 (fs/overlayfs/util.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n775 (fs/overlayfs/copy_up.c:775)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n827 (fs/overlayfs/copy_up.c:827)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n874 (fs/overlayfs/copy_up.c:874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/dir.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n543 (fs/overlayfs/dir.c:543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/dir.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n679 (fs/overlayfs/dir.c:679)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4241 (fs/namei.c:4241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4309 (fs/namei.c:4309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4333 (fs/namei.c:4333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4330 (fs/namei.c:4330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n4330 (fs/namei.c:4330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bd6bf7c10484f026505814b690104cdef27ed460#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bd6bf7c10484f026505814b690104cdef27ed460 (bd6bf7c10484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c343db455eb3105f11bb5ac290d77ab2006b0209 (c343db455eb3)