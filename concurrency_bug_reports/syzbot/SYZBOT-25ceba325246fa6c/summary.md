# SYZBOT-25ceba325246fa6c - Syzbot Bug Report

## Title
KCSAN: data-race in inet6_recvmsg / ipv6_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=25ceba325246fa6cf411eab751796bc870e9910a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=086d49058cd8471046ae9927524708820f5fd1c7 (ipv6: annotate some data-races around sk->sk_prot)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=0457e5153e0e8420134f60921349099e907264ca#n492 (net/ipv6/ipv6_sockglue.c:492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=0457e5153e0e8420134f60921349099e907264ca#n1019 (net/ipv6/ipv6_sockglue.c:1019)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=0457e5153e0e8420134f60921349099e907264ca#n1649 (net/ipv6/udp.c:1649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=0457e5153e0e8420134f60921349099e907264ca#n3489 (net/core/sock.c:3489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2180 (net/socket.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2191 (net/socket.c:2191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2188 (net/socket.c:2188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0457e5153e0e8420134f60921349099e907264ca#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0457e5153e0e8420134f60921349099e907264ca#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=0457e5153e0e8420134f60921349099e907264ca#n659 (net/ipv6/af_inet6.c:659)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2768 (net/socket.c:2768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2847 (net/socket.c:2847)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2870 (net/socket.c:2870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2863 (net/socket.c:2863)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=0457e5153e0e8420134f60921349099e907264ca#n2863 (net/socket.c:2863)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0457e5153e0e8420134f60921349099e907264ca#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0457e5153e0e8420134f60921349099e907264ca#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0457e5153e0e8420134f60921349099e907264ca (0457e5153e0e)