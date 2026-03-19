# SYZBOT-35c7109988e58496 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in kernfs_find_and_get_ns

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=35c7109988e5849600df18166ab214ba46e57a45
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n2246 (drivers/block/loop.c:2246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n938 (kernel/locking/mutex.c:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/mutex.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1104 (kernel/locking/mutex.c:1104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/dir.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n904 (fs/kernfs/dir.c:904)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/kernfs.h?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n548 (include/linux/kernfs.h:548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/sysfs/group.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n366 (fs/sysfs/group.c:366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/base/power/sysfs.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n833 (drivers/base/power/sysfs.c:833)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/base/core.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n3489 (drivers/base/core.c:3489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/base/core.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n3545 (drivers/base/core.c:3545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/backing-dev.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n876 (mm/backing-dev.c:876)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/genhd.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n633 (block/genhd.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n2180 (drivers/block/loop.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n2280 (drivers/block/loop.c:2280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n2240 (drivers/block/loop.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1069 (fs/ioctl.c:1069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=009c9aa5be652675a06d5211e1640e02bbb1c33d#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=009c9aa5be652675a06d5211e1640e02bbb1c33d (009c9aa5be65)