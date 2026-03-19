# SYZBOT-a9e3a6ff96f68188 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in netem_enqueue

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a9e3a6ff96f681881c6fe4205820477cd9b987fb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=159d2c7d8106177bd9a986fd005a311fe0d11285 (net-backports: sch_netem: fix rcu splat in netem_enqueue())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=c667186f1c01ca8970c785888868b7ffd74e51ee (arm64: KVM: Fix decoding of Rt/Rt2 when trapping AArch32 CP accesses)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sch_generic.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n492 (include/net/sch_generic.h:492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/lwtunnel.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n92 (include/net/lwtunnel.h:92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n214 (net/ipv4/ip_output.c:214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3808 (net/core/dev.c:3808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n338 (include/linux/spinlock.h:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3506 (net/core/dev.c:3506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3842 (net/core/dev.c:3842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n5438 (kernel/locking/lockdep.c:5438)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sch_generic.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n492 (include/net/sch_generic.h:492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_netem.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n479 (net/sched/sch_netem.c:479)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3531 (net/core/dev.c:3531)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3842 (net/core/dev.c:3842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n3906 (net/core/dev.c:3906)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/neighbour.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n500 (include/net/neighbour.h:500)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/neighbour.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n509 (include/net/neighbour.h:509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n228 (net/ipv4/ip_output.c:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n308 (net/ipv4/ip_output.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n290 (net/ipv4/ip_output.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n318 (net/ipv4/ip_output.c:318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n294 (include/linux/netfilter.h:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n417 (net/ipv4/ip_output.c:417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/dst.h?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n436 (include/net/dst.h:436)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n125 (net/ipv4/ip_output.c:125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n1555 (net/ipv4/ip_output.c:1555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n888 (net/ipv4/udp.c:888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n1175 (net/ipv4/udp.c:1175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n807 (net/ipv4/af_inet.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n637 (net/socket.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n657 (net/socket.c:657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n2311 (net/socket.c:2311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n2442 (net/socket.c:2442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n2439 (net/socket.c:2439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n2439 (net/socket.c:2439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4c07e2ddab5b6b57dbcb09aedbda1f484d5940cc (4c07e2ddab5b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e94f8ccde4710f9a3e51dd3bc6134c96e33f29b3 (e94f8ccde471)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=619e17cf75dd58905aa67ccd494a6ba5f19d6cc6 (619e17cf75dd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=227c3e9eb5cf3552c2cc83225df6d14adb05f8e8 (227c3e9eb5cf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3c2edc36a77420d8be05d656019dbc8c31535992 (3c2edc36a774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=574cc4539762561d96b456dbc0544d8898bd4c6e (574cc4539762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=b41dae061bbd722b9d7fa828f35d22035b218e18 (b41dae061bbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1bab8d4c488be22d57f9dd09968c90a0ddc413bf (1bab8d4c488b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=a3d3c74da49c65fc63a937fa559186b0e16adca3 (a3d3c74da49c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b5b3bd898ba99fb0fb6aed3b23ec6353a1724d6f (b5b3bd898ba9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=280ceaed79f18db930c0cc8bb21f6493490bf29c (280ceaed79f1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=b41dae061bbd722b9d7fa828f35d22035b218e18 (b41dae061bbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=b41dae061bbd722b9d7fa828f35d22035b218e18 (b41dae061bbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=b41dae061bbd722b9d7fa828f35d22035b218e18 (b41dae061bbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=a3d3c74da49c65fc63a937fa559186b0e16adca3 (a3d3c74da49c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=022c10d6c73b0a4e67a0294e55b2310626f17f75 (022c10d6c73b)