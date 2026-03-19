# SYZBOT-9f747458f5990eaa - Syzbot Bug Report

## Title
possible deadlock in fuse_reverse_inval_entry

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9f747458f5990eaa8d43
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bda9a71980e083699a0360963c0135657b73f47a (fuse: annotate lock in fuse_reverse_inval_entry())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=626bf91a292e2035af5b9d9cce35c5c138dfe06d (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78 (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dir.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1093 (fs/fuse/dir.c:1093)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dir.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1074 (fs/fuse/dir.c:1074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1540 (fs/fuse/dev.c:1540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1790 (fs/fuse/dev.c:1790)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1865 (fs/fuse/dev.c:1865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dir.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1074 (fs/fuse/dir.c:1074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n105 (lib/dump_stack.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2944 (kernel/locking/lockdep.c:2944)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2987 (kernel/locking/lockdep.c:2987)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n3776 (kernel/locking/lockdep.c:3776)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n5015 (kernel/locking/lockdep.c:5015)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n5625 (kernel/locking/lockdep.c:5625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n5590 (kernel/locking/lockdep.c:5590)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1406 (kernel/locking/rwsem.c:1406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dir.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1093 (fs/fuse/dir.c:1093)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1541 (fs/fuse/dev.c:1541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1790 (fs/fuse/dev.c:1790)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1865 (fs/fuse/dev.c:1865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fuse/dev.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1949 (fs/fuse/dev.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2114 (include/linux/fs.h:2114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n518 (fs/read_write.c:518)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n605 (fs/read_write.c:605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n658 (fs/read_write.c:658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78 (85a90500f9a1)