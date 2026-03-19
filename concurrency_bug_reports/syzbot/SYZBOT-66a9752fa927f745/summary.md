# SYZBOT-66a9752fa927f745 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in ovl_llseek

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=66a9752fa927f745385e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=531d3040bc5cf37dea01b118608347cca9325f9d (ovl: fix lock in ovl_llseek())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b1f9d3858f724ed45b279b689fb5b400d91352e3 (ovl: use ovl_inode_lock in ovl_llseek())
- Fix: https://github.com/amir73il/linux/commit/13944050595b9e87fb25689f8c5eb3fb0337194f (https://github.com/amir73il/linux.git ovl-fixes)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/overlayfs.h?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n328 (fs/overlayfs/overlayfs.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n193 (fs/overlayfs/file.c:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n821 (fs/file.c:821)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n4007 (kernel/locking/lockdep.c:4007)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n3983 (kernel/locking/lockdep.c:3983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n4241 (kernel/locking/lockdep.c:4241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n4502 (kernel/locking/lockdep.c:4502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n1228 (kernel/locking/mutex.c:1228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n740 (kernel/locking/mutex.c:740)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/overlayfs.h?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n328 (fs/overlayfs/overlayfs.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/overlayfs/file.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n193 (fs/overlayfs/file.c:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n300 (fs/read_write.c:300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n313 (fs/read_write.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n324 (fs/read_write.c:324)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n322 (fs/read_write.c:322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n322 (fs/read_write.c:322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7 (63623fd44972)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=63623fd44972d1ed2bfb6e0fb631dfcf547fd1e7 (63623fd44972)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f8788d86ab28f61f7b46eb6be375f8a726783636 (f8788d86ab28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=770fbb32d34e5d6298cc2be590c9d2fd6069aa17 (770fbb32d34e)