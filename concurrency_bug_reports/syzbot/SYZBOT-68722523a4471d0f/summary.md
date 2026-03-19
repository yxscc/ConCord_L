# SYZBOT-68722523a4471d0f - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in inet_twsk_purge

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=68722523a4471d0f68a76d881ad78bcd2fba0e19
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n617 (kernel/workqueue.c:617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n644 (kernel/workqueue.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n2251 (kernel/workqueue.c:2251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n557 (net/core/net_namespace.c:557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_timewait_sock.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n267 (net/ipv4/inet_timewait_sock.c:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n178 (net/core/net_namespace.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n595 (net/core/net_namespace.c:595)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n2276 (kernel/workqueue.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n2422 (kernel/workqueue.c:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ad347abe4a9876b1f65f408ab467137e88f77eb4#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ad347abe4a9876b1f65f408ab467137e88f77eb4 (ad347abe4a98)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9 (d72cd4ad4174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8db5efb83fa99e81c3f8dee92a6589b251f117f3 (8db5efb83fa9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7af08140979a6e7e12b78c93b8625c8d25b084e2 (7af08140979a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1e43c377a79f9189fea8f2711b399d4e8b4e609b (1e43c377a79f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=315d99318179b9cd5077ccc9f7f26a164c9fa998 (315d99318179)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=b741596468b010af2846b75f5e75a842ce344a6e (b741596468b0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5e437416ff66981d8154687cfdf7de50b1d82bfc (5e437416ff66)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=38f75922a6905b010f597fc70dbb5db28398728e (38f75922a690)