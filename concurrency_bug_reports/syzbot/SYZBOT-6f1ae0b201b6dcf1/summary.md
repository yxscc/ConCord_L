# SYZBOT-6f1ae0b201b6dcf1 - Syzbot Bug Report

## Title
KCSAN: data-race in ip6_dst_gc / ip6_dst_gc (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6f1ae0b201b6dcf12c3a6703d29abcc6101495f2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9cb7c013420f98fa6fd12fc6a5dc055170c108db (ipv6: make ip6_rt_gc_expire an atomic_t)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n3311 (net/ipv6/route.c:3311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dst.c?id=a19944809fe9942e6a96292490717904d0690c21#n86 (net/core/dst.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n344 (net/ipv6/route.c:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n3261 (net/ipv6/route.c:3261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n1807 (net/ipv6/mcast.c:1807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n2119 (net/ipv6/mcast.c:2119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n2651 (net/ipv6/mcast.c:2651)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a19944809fe9942e6a96292490717904d0690c21#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a19944809fe9942e6a96292490717904d0690c21#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=a19944809fe9942e6a96292490717904d0690c21#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n3311 (net/ipv6/route.c:3311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dst.c?id=a19944809fe9942e6a96292490717904d0690c21#n86 (net/core/dst.c:86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n344 (net/ipv6/route.c:344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/route.c?id=a19944809fe9942e6a96292490717904d0690c21#n3261 (net/ipv6/route.c:3261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n1807 (net/ipv6/mcast.c:1807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n2119 (net/ipv6/mcast.c:2119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/mcast.c?id=a19944809fe9942e6a96292490717904d0690c21#n2651 (net/ipv6/mcast.c:2651)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a19944809fe9942e6a96292490717904d0690c21#n2289 (kernel/workqueue.c:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=a19944809fe9942e6a96292490717904d0690c21#n2436 (kernel/workqueue.c:2436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=a19944809fe9942e6a96292490717904d0690c21#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a19944809fe9942e6a96292490717904d0690c21 (a19944809fe9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=42e7a03d3badebd4e70aea5362d6914dfc7c220b (42e7a03d3bad)