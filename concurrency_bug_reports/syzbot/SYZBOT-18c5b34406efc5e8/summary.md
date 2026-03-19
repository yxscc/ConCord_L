# SYZBOT-18c5b34406efc5e8 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in __clear_user

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=18c5b34406efc5e8eaec66da25fcd80002321384
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n1226 (net/netfilter/x_tables.c:1226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n8304 (kernel/sched/core.c:8304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n5067 (mm/memory.c:5067)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/lib/usercopy_64.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n20 (arch/x86/lib/usercopy_64.c:20)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/lib/usercopy_64.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n54 (arch/x86/lib/usercopy_64.c:54)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n305 (net/netfilter/x_tables.c:305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n330 (net/netfilter/x_tables.c:330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/x_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n326 (net/netfilter/x_tables.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/netfilter/ip6_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n876 (net/ipv6/netfilter/ip6_tables.c:876)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/netfilter/ip6_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n1040 (net/ipv6/netfilter/ip6_tables.c:1040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/netfilter/ip6_tables.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n1671 (net/ipv6/netfilter/ip6_tables.c:1671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_sockopt.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n116 (net/netfilter/nf_sockopt.c:116)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n1486 (net/ipv6/ipv6_sockglue.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n4252 (net/ipv4/tcp.c:4252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n2161 (net/socket.c:2161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n2176 (net/socket.c:2176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n2173 (net/socket.c:2173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n2173 (net/socket.c:2173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3 (a050a6d2b7e8)