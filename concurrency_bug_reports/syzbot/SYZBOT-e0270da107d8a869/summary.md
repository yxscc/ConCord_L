# SYZBOT-e0270da107d8a869 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in fib6_del (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e0270da107d8a8699a32c00ad52b66e71e0f4ebb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=843d926b003ea692468c8cc5bea1f9f58dfa8c75 (ipv6: avoid lockdep issue in fib6_del())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n1996 (net/ipv6/ip6_fib.c:1996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ppp/ppp_generic.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n401 (drivers/net/ppp/ppp_generic.c:401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n414 (include/linux/spinlock.h:414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2312 (net/ipv6/ip6_fib.c:2312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2613 (net/ipv6/ip6_fib.c:2613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n359 (include/linux/spinlock.h:359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2245 (net/ipv6/ip6_fib.c:2245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n1996 (net/ipv6/ip6_fib.c:1996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2180 (net/ipv6/ip6_fib.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2102 (net/ipv6/ip6_fib.c:2102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2150 (net/ipv6/ip6_fib.c:2150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2230 (net/ipv6/ip6_fib.c:2230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2246 (net/ipv6/ip6_fib.c:2246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2257 (net/ipv6/ip6_fib.c:2257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2320 (net/ipv6/ip6_fib.c:2320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ndisc.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n1805 (net/ipv6/ndisc.c:1805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2033 (net/core/dev.c:2033)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2045 (net/core/dev.c:2045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2059 (net/core/dev.c:2059)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n1634 (net/core/dev.c:1634)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n9261 (net/core/dev.c:9261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n9329 (net/core/dev.c:9329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n10410 (net/core/dev.c:10410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n2774 (include/linux/netdevice.h:2774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ppp/ppp_generic.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n403 (drivers/net/ppp/ppp_generic.c:403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n281 (fs/file_table.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n141 (kernel/task_work.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n188 (include/linux/tracehook.h:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n163 (kernel/entry/common.c:163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n190 (kernel/entry/common.c:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822#n265 (kernel/entry/common.c:265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f4d51dffc6c01a9e94650d95ce0104964f8ae822 (f4d51dffc6c0)