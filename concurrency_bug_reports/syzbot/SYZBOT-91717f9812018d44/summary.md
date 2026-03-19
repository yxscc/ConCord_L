# SYZBOT-91717f9812018d44 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in vfree

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=91717f9812018d44d028efe4e426914e386489b2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n1226 (net/netfilter/x_tables.c:1226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmalloc.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n2639 (mm/vmalloc.c:2639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/netfilter/ip_tables.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n867 (net/ipv4/netfilter/ip_tables.c:867)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/netfilter/ip_tables.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n1023 (net/ipv4/netfilter/ip_tables.c:1023)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/netfilter/ip_tables.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n1662 (net/ipv4/netfilter/ip_tables.c:1662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_sockopt.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n116 (net/netfilter/nf_sockopt.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n1777 (net/ipv4/ip_sockglue.c:1777)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n2161 (net/socket.c:2161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n2176 (net/socket.c:2176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n2173 (net/socket.c:2173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n2173 (net/socket.c:2173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8ac91e6c6033ebc12c5c1e4aa171b81a662bd70f (8ac91e6c6033)