# SYZBOT-eaff3d717017b98e - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in do_ipv6_setsockopt

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=eaff3d717017b98e1c82d72ceba5aa63ce735ae5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n8294 (kernel/sched/core.c:8294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n5018 (mm/memory.c:5018)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/usercopy.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n13 (lib/usercopy.c:13)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/uaccess.h?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n192 (include/linux/uaccess.h:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sockptr.h?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n48 (include/linux/sockptr.h:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/sockptr.h?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n55 (include/linux/sockptr.h:55)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n405 (net/ipv6/ipv6_sockglue.c:405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n1003 (net/ipv6/ipv6_sockglue.c:1003)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n3643 (net/ipv4/tcp.c:3643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n2117 (net/socket.c:2117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n2128 (net/socket.c:2128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n2125 (net/socket.c:2125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n2125 (net/socket.c:2125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=81b1d39fd39a0ecfd30606714bcc05da586044f9#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=81b1d39fd39a0ecfd30606714bcc05da586044f9 (81b1d39fd39a)