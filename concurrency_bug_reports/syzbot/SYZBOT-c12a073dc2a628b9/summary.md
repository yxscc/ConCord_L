# SYZBOT-c12a073dc2a628b9 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in wg_ratelimiter_gc_entries

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c12a073dc2a628b9b76cadbd1dc92555af2a12b3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/atomic64_64.h?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-instrumented.h?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/atomic-long.h?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n617 (kernel/workqueue.c:617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n644 (kernel/workqueue.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n2251 (kernel/workqueue.c:2251)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/ratelimiter.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n78 (drivers/net/wireguard/ratelimiter.c:78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n2276 (kernel/workqueue.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n2422 (kernel/workqueue.c:2422)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n313 (kernel/kthread.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238#n294 (arch/x86/entry/entry_64.S:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f21b807c3cf8cd7c5ca9e406b27bf1cd2f1c1238 (f21b807c3cf8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3 (a050a6d2b7e8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=81b1d39fd39a0ecfd30606714bcc05da586044f9 (81b1d39fd39a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8124c8a6b35386f73523d27eacb71b5364a68c4c (8124c8a6b353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2f7b98d1e55ccd34e4998bf5f321ec7b9d6b451b (2f7b98d1e55c)