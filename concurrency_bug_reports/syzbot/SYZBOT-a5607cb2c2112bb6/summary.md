# SYZBOT-a5607cb2c2112bb6 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in exit_mmap

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a5607cb2c2112bb6986a8a69aa9b621ba70ab8ad
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n3220 (mm/mmap.c:3220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n1096 (kernel/fork.c:1096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n1117 (kernel/fork.c:1117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n502 (kernel/exit.c:502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n813 (kernel/exit.c:813)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n923 (kernel/exit.c:923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n2818 (kernel/signal.c:2818)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n789 (arch/x86/kernel/signal.c:789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n147 (kernel/entry/common.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n171 (kernel/entry/common.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n208 (kernel/entry/common.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n290 (kernel/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n301 (kernel/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=315d99318179b9cd5077ccc9f7f26a164c9fa998#n57 (arch/x86/entry/common.c:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=315d99318179b9cd5077ccc9f7f26a164c9fa998 (315d99318179)