# SYZBOT-290af4ba353cd50e - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __ext4_mark_inode_dirty

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=290af4ba353cd50ec3d3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n161 (kernel/acct.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n576 (kernel/acct.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n602 (kernel/acct.c:602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n578 (kernel/acct.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n602 (kernel/acct.c:602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n263 (fs/ext4/file.c:263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n5908 (fs/ext4/inode.c:5908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n5947 (fs/ext4/inode.c:5947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs-writeback.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n2274 (fs/fs-writeback.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n2404 (include/linux/fs.h:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n2223 (fs/buffer.c:2223)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n3110 (fs/ext4/inode.c:3110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n3671 (mm/filemap.c:3671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n269 (fs/ext4/file.c:269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n680 (fs/ext4/file.c:680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n550 (fs/read_write.c:550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n519 (kernel/acct.c:519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n578 (kernel/acct.c:578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/acct.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n602 (kernel/acct.c:602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n816 (kernel/exit.c:816)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n923 (kernel/exit.c:923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n2835 (kernel/signal.c:2835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n789 (arch/x86/kernel/signal.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n147 (kernel/entry/common.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n171 (kernel/entry/common.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e (f88cd3fb9df2)