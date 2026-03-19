# SYZBOT-f6e95af74472292a - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_send_challenge_ack / tcp_send_challenge_ack

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f6e95af74472292ab1c50af3d6ac36cd4a683432
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8c70521238b7863c2af607e20bcba20f974c969b (tcp: annotate data-race around challenge_timestamp)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n3632 (net/ipv4/tcp_input.c:3632)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n5778 (net/ipv4/tcp_input.c:5778)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n6507 (net/ipv4/tcp_input.c:6507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_ipv4.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n1684 (net/ipv4/tcp_ipv4.c:1684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_ipv4.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n2078 (net/ipv4/tcp_ipv4.c:2078)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n205 (net/ipv4/ip_input.c:205)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n233 (net/ipv4/ip_input.c:233)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n307 (include/linux/netfilter.h:307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n254 (net/ipv4/ip_input.c:254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/dst.h?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n461 (include/net/dst.h:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n444 (net/ipv4/ip_input.c:444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n307 (include/linux/netfilter.h:307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n564 (net/ipv4/ip_input.c:564)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n5485 (net/core/dev.c:5485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n5599 (net/core/dev.c:5599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n5927 (net/core/dev.c:5927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n6511 (net/core/dev.c:6511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n6578 (net/core/dev.c:6578)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n6689 (net/core/dev.c:6689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n571 (kernel/softirq.c:571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n934 (kernel/softirq.c:934)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/smpboot.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n164 (kernel/smpboot.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n3636 (net/ipv4/tcp_input.c:3636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n5778 (net/ipv4/tcp_input.c:5778)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_input.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n6507 (net/ipv4/tcp_input.c:6507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_ipv4.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n1684 (net/ipv4/tcp_ipv4.c:1684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n1100 (include/net/sock.h:1100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n2852 (net/core/sock.c:2852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n3408 (net/core/sock.c:3408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n593 (net/ipv4/af_inet.c:593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n685 (net/ipv4/af_inet.c:685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n724 (net/ipv4/af_inet.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n1976 (net/socket.c:1976)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n1993 (net/socket.c:1993)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n2003 (net/socket.c:2003)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n2000 (net/socket.c:2000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n2000 (net/socket.c:2000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=dcf8e5633e2e69ad60b730ab5905608b756a032f#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dcf8e5633e2e69ad60b730ab5905608b756a032f (dcf8e5633e2e)