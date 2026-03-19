# SYZBOT-dde0cc3395173544 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in getname_flags

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=dde0cc33951735441301
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n5018 (mm/memory.c:5018)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/strncpy_from_user.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n117 (lib/strncpy_from_user.c:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n149 (fs/namei.c:149)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n2733 (fs/namei.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n2733 (fs/namei.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/namei.h?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n60 (include/linux/namei.h:60)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n425 (fs/open.c:425)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2bb25b3a748af6f11df42298e80b9863ed23f2b3 (2bb25b3a748a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3dbdb38e286903ec220aaf1fb29a8d94297da246 (3dbdb38e2869)