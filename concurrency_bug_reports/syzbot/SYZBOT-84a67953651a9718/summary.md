# SYZBOT-84a67953651a9718 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in xfs_iunlock

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=84a67953651a971809ba
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8241f7f983b972823431d762f7c3c9fe0f2a7b00 (xfs: don't iunlock the quota ip when quota block)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/mrlock.h?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n74 (fs/xfs/mrlock.h:74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_inode.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n329 (fs/xfs/xfs_inode.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n211 (fs/super.c:211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n502 (fs/super.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1595 (include/linux/fs.h:1595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_trans.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n264 (fs/xfs/xfs_trans.c:264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n3484 (kernel/locking/lockdep.c:3484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n3691 (kernel/locking/lockdep.c:3691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n3939 (kernel/locking/lockdep.c:3939)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n132 (kernel/locking/rwsem.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/mrlock.h?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n74 (fs/xfs/mrlock.h:74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_inode.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n329 (fs/xfs/xfs_inode.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_inode_item.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n600 (fs/xfs/xfs_inode_item.c:600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_trans.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n790 (fs/xfs/xfs_trans.c:790)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_trans.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1047 (fs/xfs/xfs_trans.c:1047)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_dquot.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n623 (fs/xfs/xfs_dquot.c:623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_dquot.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n766 (fs/xfs/xfs_dquot.c:766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_qm.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1080 (fs/xfs/xfs_qm.c:1080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_qm.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1194 (fs/xfs/xfs_qm.c:1194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_itable.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n302 (fs/xfs/xfs_itable.c:302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_itable.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n487 (fs/xfs/xfs_itable.c:487)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_qm.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1340 (fs/xfs/xfs_qm.c:1340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_qm.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1459 (fs/xfs/xfs_qm.c:1459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_mount.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n982 (fs/xfs/xfs_mount.c:982)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1703 (fs/xfs/xfs_super.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1119 (fs/super.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1770 (fs/xfs/xfs_super.c:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1222 (fs/super.c:1222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n1037 (fs/namespace.c:1037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n2509 (fs/namespace.c:2509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n2512 (fs/namespace.c:2512)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n2842 (fs/namespace.c:2842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n3058 (fs/namespace.c:3058)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n3035 (fs/namespace.c:3035)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=86bbbebac1933e6e95e8234c4f7d220c5ddd38bc (86bbbebac193)