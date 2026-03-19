# SYZBOT-5db0dfc1c0a58966 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in nfqnl_reinject

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5db0dfc1c0a58966ba9a77fb20d1f992807bae45
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dc21c6cc3d6986d938efbf95de62473982c98dec (netfilter: nfnetlink_queue: acquire rcu_read_lock() in instance_destroy_rcu())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n261 (net/netfilter/nfnetlink_queue.c:261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/rcupdate.h?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n329 (include/linux/rcupdate.h:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n2529 (kernel/rcu/tree.c:2529)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n2809 (kernel/rcu/tree.c:2809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/spinlock.h?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n356 (include/linux/spinlock.h:356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n405 (net/netfilter/nfnetlink_queue.c:405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n172 (net/netfilter/nfnetlink_queue.c:172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n114 (lib/dump_stack.c:114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n6712 (kernel/locking/lockdep.c:6712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n323 (net/netfilter/nfnetlink_queue.c:323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n397 (net/netfilter/nfnetlink_queue.c:397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n410 (net/netfilter/nfnetlink_queue.c:410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netfilter/nfnetlink_queue.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n172 (net/netfilter/nfnetlink_queue.c:172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n2535 (kernel/rcu/tree.c:2535)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n2809 (kernel/rcu/tree.c:2809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/softirq.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n554 (kernel/softirq.c:554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/softirq.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n928 (kernel/softirq.c:928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/smpboot.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n164 (kernel/smpboot.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/kthread.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/kernel/process.c?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/entry_64.S?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=ccf23c916ca35239a924ec8649cc88b1ef25d3d9 (ccf23c916ca3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5c1672705a1a2389f5ad78e0fea6f08ed32d6f18 (5c1672705a1a)