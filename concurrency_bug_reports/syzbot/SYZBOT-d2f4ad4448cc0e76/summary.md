# SYZBOT-d2f4ad4448cc0e76 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in do_recvmmsg

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=d2f4ad4448cc0e76a9bac6a2da68baa6c53ec5cb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2739 (net/socket.c:2739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2784 (net/socket.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2807 (net/socket.c:2807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2800 (net/socket.c:2800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n2800 (net/socket.c:2800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9 (cd1245d75ce9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd1245d75ce93b8fd206f4b34eb58bcfe156d5e9 (cd1245d75ce9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=368094df48e680fa51cedb68537408cfa64b788e (368094df48e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f88cd3fb9df228e5ce4e13ec3dbad671ddb2146e (f88cd3fb9df2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6799d4f2da496cab9b3fd26283a8ce3639b1a88d (6799d4f2da49)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7ac3a1c1ae5152e1d18cf6df5b6c3c9847535e78 (7ac3a1c1ae51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=25a1298726e97b9d25379986f5d54d9e62ad6e93 (25a1298726e9)