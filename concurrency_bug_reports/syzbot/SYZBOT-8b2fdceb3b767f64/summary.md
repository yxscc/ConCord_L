# SYZBOT-8b2fdceb3b767f64 - Syzbot Bug Report

## Title
KCSAN: data-race in fib6_clean_node / inet6_csk_route_socket

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8b2fdceb3b767f645d811c95c063de4a740c343f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aafc2e3285c2d7a79b7ee15221c19fbeca7b1509 (ipv6: annotate accesses to fn->fn_sernum)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2178 (net/ipv6/ip6_fib.c:2178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2112 (net/ipv6/ip6_fib.c:2112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2160 (net/ipv6/ip6_fib.c:2160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2240 (net/ipv6/ip6_fib.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2256 (net/ipv6/ip6_fib.c:2256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_fib.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2281 (net/ipv6/ip6_fib.c:2281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/net_namespace.h?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n488 (include/net/net_namespace.h:488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/addrconf.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n4230 (net/ipv6/addrconf.c:4230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2454 (kernel/workqueue.c:2454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n359 (kernel/kthread.c:359)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip6_fib.h?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n285 (include/net/ip6_fib.h:285)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip6_fib.h?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n306 (include/net/ip6_fib.h:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip6_route.h?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n234 (include/net/ip6_route.h:234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/inet6_connection_sock.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n109 (net/ipv6/inet6_connection_sock.c:109)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/inet6_connection_sock.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n121 (net/ipv6/inet6_connection_sock.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_output.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1402 (net/ipv4/tcp_output.c:1402)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_output.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1420 (net/ipv4/tcp_output.c:1420)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_output.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2680 (net/ipv4/tcp_output.c:2680)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_output.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n2864 (net/ipv4/tcp_output.c:2864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n725 (net/ipv4/tcp.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mptcp/protocol.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1491 (net/mptcp/protocol.c:1491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mptcp/protocol.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1578 (net/mptcp/protocol.c:1578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mptcp/protocol.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1764 (net/mptcp/protocol.c:1764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n643 (net/ipv6/af_inet6.c:643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n3086 (net/core/sock.c:3086)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n834 (net/ipv4/af_inet.c:834)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n3492 (net/socket.c:3492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1007 (net/socket.c:1007)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n364 (fs/splice.c:364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n418 (fs/splice.c:418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n562 (fs/splice.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n597 (fs/splice.c:597)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n746 (fs/splice.c:746)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n767 (fs/splice.c:767)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n936 (fs/splice.c:936)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n891 (fs/splice.c:891)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/splice.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n979 (fs/splice.c:979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1245 (fs/read_write.c:1245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1310 (fs/read_write.c:1310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1296 (fs/read_write.c:1296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n1296 (fs/read_write.c:1296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1d1df41c5a33359a00e919d54eaebfb789711fdc#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1d1df41c5a33359a00e919d54eaebfb789711fdc (1d1df41c5a33)