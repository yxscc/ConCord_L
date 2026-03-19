# SYZBOT-489839a57af01d6f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in vm_mmap_pgoff

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=489839a57af01d6ffbcf0d54bb0be3501b1ba7ba
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1416 (kernel/locking/rwsem.c:1416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n87 (include/linux/mmap_lock.h:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n517 (mm/util.c:517)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n1638 (mm/mmap.c:1638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae (97e5bf604b7a)