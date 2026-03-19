# SYZBOT-1651b5234028c294 - Syzbot Bug Report

## Title
KCSAN: data-race in ip_vs_add_service / ip_vs_out_hook

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=1651b5234028c294c339
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=944b6b216c0387ac3050cd8b773819ae360bfb1c (ipvs: Use READ_ONCE/WRITE_ONCE for ipvs->enable)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipvs/ip_vs_ctl.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1488 (net/netfilter/ipvs/ip_vs_ctl.c:1488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipvs/ip_vs_ctl.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2808 (net/netfilter/ipvs/ip_vs_ctl.c:2808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_sockopt.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n101 (net/netfilter/nf_sockopt.c:101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1424 (net/ipv4/ip_sockglue.c:1424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n3081 (net/ipv4/udp.c:3081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n3903 (net/core/sock.c:3903)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2344 (net/socket.c:2344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2369 (net/socket.c:2369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2375 (net/socket.c:2375)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2372 (net/socket.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2372 (net/socket.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=07e27ad16399afcd693be20211b0dfae63e0615f#n55 (arch/x86/include/generated/asm/syscalls_64.h:55)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/ipvs/ip_vs_core.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1356 (net/netfilter/ipvs/ip_vs_core.c:1356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=07e27ad16399afcd693be20211b0dfae63e0615f#n158 (include/linux/netfilter.h:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/core.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n623 (net/netfilter/core.c:623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=07e27ad16399afcd693be20211b0dfae63e0615f#n273 (include/linux/netfilter.h:273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n118 (net/ipv4/ip_output.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n127 (net/ipv4/ip_output.c:127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1506 (net/ipv4/ip_output.c:1506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1195 (net/ipv4/udp.c:1195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/udp.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n1484 (net/ipv4/udp.c:1484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n851 (net/ipv4/af_inet.c:851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n729 (net/socket.c:729)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2614 (net/socket.c:2614)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2668 (net/socket.c:2668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2757 (net/socket.c:2757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2784 (net/socket.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2781 (net/socket.c:2781)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n2781 (net/socket.c:2781)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=07e27ad16399afcd693be20211b0dfae63e0615f#n308 (arch/x86/include/generated/asm/syscalls_64.h:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=07e27ad16399afcd693be20211b0dfae63e0615f#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=07e27ad16399afcd693be20211b0dfae63e0615f (07e27ad16399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=01a412d06bc5786eb4e44a6c8f0f4659bd4c9864 (01a412d06bc5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd2e103d57e5615f9bb027d772f93b9efd567224 (cd2e103d57e5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a5806cd506af5a7c19bcd596e4708b5c464bfd21 (a5806cd506af)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f15d97df5afae16f40ecef942031235d1c6ba14f (f15d97df5afa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8560697b23dc2f405cb463af2b17256a9888129d (8560697b23dc)