# SYZBOT-c793c1062ef48ce1 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in get_counters (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c793c1062ef48ce13eac4fe9ee59b1e348d9ed7a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n1226 (net/netfilter/x_tables.c:1226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n8303 (kernel/sched/core.c:8303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/netfilter/ip_tables.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n765 (net/ipv4/netfilter/ip_tables.c:765)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/netfilter/ip_tables.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n805 (net/ipv4/netfilter/ip_tables.c:805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_sockopt.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n116 (net/netfilter/nf_sockopt.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n1777 (net/ipv4/ip_sockglue.c:1777)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n1756 (net/ipv4/ip_sockglue.c:1756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n4252 (net/ipv4/tcp.c:4252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n2148 (net/socket.c:2148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n2163 (net/socket.c:2163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n2160 (net/socket.c:2160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n2160 (net/socket.c:2160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=625acffd7ae2c52898d249e6c5c39f348db0d8df#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=625acffd7ae2c52898d249e6c5c39f348db0d8df (625acffd7ae2)