# SYZBOT-a6e6c1a9300993ff - Syzbot Bug Report

## Title
KCSAN: data-race in fib6_info_hw_flags_set / fib6_purge_rt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a6e6c1a9300993fff2c83e3f3787710170c0d7e0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d95d6320ba7a51d61c097ffc3bcafcf70283414e (ipv6: fix data-race in fib6_info_hw_flags_set / fib6_purge_rt)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n1007 (net/ipv6/ip6_fib.c:1007)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n1033 (net/ipv6/ip6_fib.c:1033)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n1983 (net/ipv6/ip6_fib.c:1983)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n2028 (net/ipv6/ip6_fib.c:2028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n3876 (net/ipv6/route.c:3876)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n3891 (net/ipv6/route.c:3891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/anycast.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n374 (net/ipv6/anycast.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/anycast.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n387 (net/ipv6/anycast.c:387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/anycast.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n207 (net/ipv6/anycast.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/anycast.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n220 (net/ipv6/anycast.c:220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n476 (net/ipv6/af_inet6.c:476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n650 (net/socket.c:650)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n1318 (net/socket.c:1318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n280 (fs/file_table.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n313 (fs/file_table.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n164 (kernel/task_work.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/tracehook.h?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n189 (include/linux/tracehook.h:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n175 (kernel/entry/common.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n289 (kernel/entry/common.c:289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n300 (kernel/entry/common.c:300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n86 (arch/x86/entry/common.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n6230 (net/ipv6/route.c:6230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n668 (drivers/net/netdevsim/fib.c:668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n691 (drivers/net/netdevsim/fib.c:691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n756 (drivers/net/netdevsim/fib.c:756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n853 (drivers/net/netdevsim/fib.c:853)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n886 (drivers/net/netdevsim/fib.c:886)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n1477 (drivers/net/netdevsim/fib.c:1477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n2454 (kernel/workqueue.c:2454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=a33f5c380c4bd3fa5278d690421b72052456d9fe#n327 (kernel/kthread.c:327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a33f5c380c4bd3fa5278d690421b72052456d9fe (a33f5c380c4b)