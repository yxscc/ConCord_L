# SYZBOT-cf7393b4bd452eeb - Syzbot Bug Report

## Title
KASAN: use-after-free Write in prb_fill_curr_block

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cf7393b4bd452eebfbd5ce0a7de3f4db51c46aed
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=eb73190f4fbeedf762394e92d6a4ec9ace684c88 (net/packet: refine check for priv area size)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1016 (net/packet/af_packet.c:1016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1039 (net/packet/af_packet.c:1039)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n436 (mm/kasan/report.c:436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1016 (net/packet/af_packet.c:1016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1039 (net/packet/af_packet.c:1039)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1094 (net/packet/af_packet.c:1094)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1117 (net/packet/af_packet.c:1117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/packet/af_packet.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n2282 (net/packet/af_packet.c:2282)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n2018 (net/core/dev.c:2018)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n3049 (net/core/dev.c:3049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n3069 (net/core/dev.c:3069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n3584 (net/core/dev.c:3584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n3617 (net/core/dev.c:3617)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/neighbour.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n1358 (net/core/neighbour.c:1358)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/neighbour.h?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n482 (include/net/neighbour.h:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n120 (net/ipv6/ip6_output.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n154 (net/ipv6/ip6_output.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n277 (include/linux/netfilter.h:277)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n171 (net/ipv6/ip6_output.c:171)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/dst.h?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n444 (include/net/dst.h:444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n288 (include/linux/netfilter.h:288)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ndisc.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n491 (net/ipv6/ndisc.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ndisc.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n633 (net/ipv6/ndisc.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/addrconf.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n4033 (net/ipv6/addrconf.c:4033)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n2145 (kernel/workqueue.c:2145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n2279 (kernel/workqueue.c:2279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n240 (kernel/kthread.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=dd52cb879063ca5470d5a093c32180ba74fa528e#n412 (arch/x86/entry/entry_64.S:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd52cb879063ca5470d5a093c32180ba74fa528e (dd52cb879063)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=af066ed3d45551e703d95d7e6c67d36a63809bc2 (af066ed3d455)