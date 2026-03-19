# SYZBOT-79655d6426ae2d7c - Syzbot Bug Report

## Title
KCSAN: data-race in __inet_hash_connect / inet_send_prepare (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=79655d6426ae2d7c83c0c8d2d1d7355f9f23e750
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dcd01eeac14486b56a790f5cce9b823440ba5b34 (inet: annotate data race in inet_send_prepare() and inet_dgram_connect())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_hashtables.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n98 (net/ipv4/inet_hashtables.c:98)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_hashtables.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n829 (net/ipv4/inet_hashtables.c:829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/inet6_hashtables.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n327 (net/ipv6/inet6_hashtables.c:327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/tcp_ipv6.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n311 (net/ipv6/tcp_ipv6.c:311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n664 (net/ipv4/af_inet.c:664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n1190 (net/ipv4/tcp.c:1190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n1232 (net/ipv4/tcp.c:1232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n1458 (net/ipv4/tcp.c:1458)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n642 (net/ipv6/af_inet6.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n806 (net/ipv4/af_inet.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n639 (net/ipv6/af_inet6.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n654 (net/socket.c:654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n674 (net/socket.c:674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2350 (net/socket.c:2350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2404 (net/socket.c:2404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2490 (net/socket.c:2490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2519 (net/socket.c:2519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n2516 (net/socket.c:2516)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8ecfa36cd4db3275bf3b6c6f32c7e3c6bb537de2 (8ecfa36cd4db)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=368094df48e680fa51cedb68537408cfa64b788e (368094df48e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a050a6d2b7e80ca52b2f4141eaf3420d201b72b3 (a050a6d2b7e8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1fe5501ba1abf2b7e78295df73675423bd6899a0 (1fe5501ba1ab)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7af08140979a6e7e12b78c93b8625c8d25b084e2 (7af08140979a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf05bf16c76bb44ab5156223e1e58e26dfe30a88 (bf05bf16c76b)