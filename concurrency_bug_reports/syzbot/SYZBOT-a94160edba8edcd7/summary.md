# SYZBOT-a94160edba8edcd7 - Syzbot Bug Report

## Title
KCSAN: data-race in netlink_recvmsg / netlink_recvmsg (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a94160edba8edcd7ed96387a5c92ab6914000242
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d0f95894fda7d4f895b29c1097f92d7fee278cb2 (netlink: annotate data-races around sk->sk_err)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1994 (net/netlink/af_netlink.c:1994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1027 (net/socket.c:1027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1049 (net/socket.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2229 (net/socket.c:2229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2247 (net/socket.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2243 (net/socket.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2243 (net/socket.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1994 (net/netlink/af_netlink.c:1994)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1027 (net/socket.c:1027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n1049 (net/socket.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2229 (net/socket.c:2229)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2247 (net/socket.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2243 (net/socket.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n2243 (net/socket.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9ed22ae6be817d7a3f5c15ca22cbc9d3963b481d (9ed22ae6be81)