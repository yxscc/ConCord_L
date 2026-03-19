# SYZBOT-81b74dd71535b20d - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in dup_mmap

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=81b74dd71535b20d11a89f7b23ead1eadee98936
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n483 (kernel/fork.c:483)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n87 (include/linux/mmap_lock.h:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n484 (kernel/fork.c:484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n78 (include/linux/mmap_lock.h:78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n493 (kernel/fork.c:493)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n1405 (kernel/locking/rwsem.c:1405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n494 (include/linux/fs.h:494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n565 (kernel/fork.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n1374 (kernel/fork.c:1374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n1426 (kernel/fork.c:1426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n2116 (kernel/fork.c:2116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n2503 (kernel/fork.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n2620 (kernel/fork.c:2620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n2604 (kernel/fork.c:2604)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n2604 (kernel/fork.c:2604)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d7c5303fbc8ac874ae3e597a5a0d3707dc0230b4 (d7c5303fbc8a)