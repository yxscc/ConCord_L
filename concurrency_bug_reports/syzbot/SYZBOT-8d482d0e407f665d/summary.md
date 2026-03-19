# SYZBOT-8d482d0e407f665d - Syzbot Bug Report

## Title
KCSAN: data-race in udpv6_sendmsg / udpv6_sendmsg (6)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8d482d0e407f665d9d10
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=482521d8e0c6520429478aa6866cd44128b33d5d (udp: annotate data-races around up->pending)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n1596 (net/ipv6/udp.c:1596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n657 (net/ipv6/af_inet6.c:657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2192 (net/socket.c:2192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2204 (net/socket.c:2204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2200 (net/socket.c:2200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2200 (net/socket.c:2200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n1373 (net/ipv6/udp.c:1373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n657 (net/ipv6/af_inet6.c:657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2586 (net/socket.c:2586)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2640 (net/socket.c:2640)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2726 (net/socket.c:2726)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2755 (net/socket.c:2755)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2752 (net/socket.c:2752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n2752 (net/socket.c:2752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0dd3ee31125508cd67f7e7172247f05b7fd1753a (0dd3ee311255)