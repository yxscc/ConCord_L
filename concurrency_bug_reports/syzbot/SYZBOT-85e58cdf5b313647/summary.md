# SYZBOT-85e58cdf5b313647 - Syzbot Bug Report

## Title
possible deadlock in ovl_copy_up_flags

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=85e58cdf5b3136471d4b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=db03d39053a97d2f2a6baec025ebdacbab5886d2 (ovl: fix copy-up in tmpfile)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9a87907de3597a339cc129229d1a20bc7365ea5f (ovl: implement tmpfile)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git/commit/?id=f74ee925761ead1a07a5e42e1cb1f2d59ab75b8c (git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git f74ee925761ead1a07a5e42e1cb1f2d59ab75b8c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n967 (fs/overlayfs/copy_up.c:967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1168 (fs/overlayfs/copy_up.c:1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1223 (fs/overlayfs/copy_up.c:1223)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n409 (fs/namespace.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n409 (fs/namespace.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n409 (fs/namespace.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/overlayfs.h?id=771ed66105de9106a6f3e4311e06451881cdac5e#n657 (fs/overlayfs/overlayfs.h:657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n719 (fs/overlayfs/util.c:719)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n114 (lib/dump_stack.c:114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3062 (kernel/locking/lockdep.c:3062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3856 (kernel/locking/lockdep.c:3856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n5137 (kernel/locking/lockdep.c:5137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n5754 (kernel/locking/lockdep.c:5754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/percpu-rwsem.h?id=771ed66105de9106a6f3e4311e06451881cdac5e#n51 (include/linux/percpu-rwsem.h:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1655 (include/linux/fs.h:1655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1791 (include/linux/fs.h:1791)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/util.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n31 (fs/overlayfs/util.c:31)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n967 (fs/overlayfs/copy_up.c:967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1168 (fs/overlayfs/copy_up.c:1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/copy_up.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1223 (fs/overlayfs/copy_up.c:1223)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/dir.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1317 (fs/overlayfs/dir.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/dir.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1373 (fs/overlayfs/dir.c:1373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3701 (fs/namei.c:3701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3764 (fs/namei.c:3764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3798 (fs/namei.c:3798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n3834 (fs/namei.c:3834)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1405 (fs/open.c:1405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1420 (fs/open.c:1420)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1428 (fs/open.c:1428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1424 (fs/open.c:1424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n1424 (fs/open.c:1424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=771ed66105de9106a6f3e4311e06451881cdac5e#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=771ed66105de9106a6f3e4311e06451881cdac5e (771ed66105de)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=96e09b8f81668278e2bb70db4cbf80d7549bf7a1 (96e09b8f8166)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c75962170e49f24399141276ae119e6a879f36dc (c75962170e49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2ccbdf43d5e758f8493a95252073cf9078a5fea5 (2ccbdf43d5e7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=771ed66105de9106a6f3e4311e06451881cdac5e (771ed66105de)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=771ed66105de9106a6f3e4311e06451881cdac5e (771ed66105de)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c75962170e49f24399141276ae119e6a879f36dc (c75962170e49)