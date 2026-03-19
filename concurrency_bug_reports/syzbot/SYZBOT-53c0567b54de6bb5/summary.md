# SYZBOT-53c0567b54de6bb5 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __copy_msghdr_from_user

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=53c0567b54de6bb565cb479901d77736005704ea
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n5067 (mm/memory.c:5067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/usercopy.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n13 (lib/usercopy.c:13)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/uaccess.h?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n192 (include/linux/uaccess.h:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2232 (net/socket.c:2232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2283 (net/socket.c:2283)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2535 (net/socket.c:2535)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2607 (net/socket.c:2607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2705 (net/socket.c:2705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2784 (net/socket.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2807 (net/socket.c:2807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2800 (net/socket.c:2800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n2800 (net/socket.c:2800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=97e5bf604b7a0d6e1b3e00fe31d5fd4b9bffeaae (97e5bf604b7a)