# SYZBOT-95af0aea576730ef - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __lock_sock_fast (2)

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=95af0aea576730efb5bed6052908f473f9b2c7d8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d6a9608af9a75d13243d217f6ce1e30e57d56ffe (mptcp: fix possible deadlock in subflow diag)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/core/sock.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n3553 (net/core/sock.c:3553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/spinlock.h?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n351 (include/linux/spinlock.h:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1038 (net/ipv4/inet_diag.c:1038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/stacktrace.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n291 (arch/arm64/kernel/stacktrace.c:291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/stacktrace.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n298 (arch/arm64/kernel/stacktrace.c:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/lib/dump_stack.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/sched/core.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n10176 (kernel/sched/core.c:10176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/kernel/sched/core.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n10105 (kernel/sched/core.c:10105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/core/sock.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n3553 (net/core/sock.c:3553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/net/sock.h?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1725 (include/net/sock.h:1725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/mptcp/diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n28 (net/mptcp/diag.c:28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/tcp_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n100 (net/ipv4/tcp_diag.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/tcp_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n137 (net/ipv4/tcp_diag.c:137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n345 (net/ipv4/inet_diag.c:345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1061 (net/ipv4/inet_diag.c:1061)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/tcp_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n188 (net/ipv4/tcp_diag.c:188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1263 (net/ipv4/inet_diag.c:1263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1371 (net/ipv4/inet_diag.c:1371)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2264 (net/netlink/af_netlink.c:2264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2370 (net/netlink/af_netlink.c:2370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/include/linux/netlink.h?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n338 (include/linux/netlink.h:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/ipv4/inet_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1405 (net/ipv4/inet_diag.c:1405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2543 (net/netlink/af_netlink.c:2543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/core/sock_diag.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n280 (net/core/sock_diag.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1341 (net/netlink/af_netlink.c:1341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1367 (net/netlink/af_netlink.c:1367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/netlink/af_netlink.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n1908 (net/netlink/af_netlink.c:1908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2584 (net/socket.c:2584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2638 (net/socket.c:2638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2676 (net/socket.c:2676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/net/socket.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n2674 (net/socket.c:2674)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n34 (arch/arm64/kernel/syscall.c:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n48 (arch/arm64/kernel/syscall.c:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n133 (arch/arm64/kernel/syscall.c:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/syscall.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n152 (arch/arm64/kernel/syscall.c:152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n712 (arch/arm64/kernel/entry-common.c:712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry-common.c?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n730 (arch/arm64/kernel/entry-common.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/tree/arch/arm64/kernel/entry.S?id=381f163531d8ea8087eb080ed255a69f64f4c5ea#n598 (arch/arm64/kernel/entry.S:598)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=381f163531d8ea8087eb080ed255a69f64f4c5ea (381f163531d8)