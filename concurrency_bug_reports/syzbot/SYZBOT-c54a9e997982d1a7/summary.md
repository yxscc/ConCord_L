# SYZBOT-c54a9e997982d1a7 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __lock_sock_fast

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c54a9e997982d1a7dc11
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=57fc0f1ceaa4016354cf6f88533e20b56190e41a (mptcp: ensure listener is unhashed before updating the sk status)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n3549 (net/core/sock.c:3549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n279 (net/core/sock_diag.c:279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n259 (net/core/sock_diag.c:259)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n248 (net/core/sock_diag.c:248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n2215 (net/netlink/af_netlink.c:2215)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/inet_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n63 (net/ipv4/inet_diag.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n95 (net/mptcp/mptcp_diag.c:95)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n197 (net/mptcp/mptcp_diag.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/spinlock.h?id=98e95872f2b818c74872d073eaa4c937579d41fc#n350 (include/linux/spinlock.h:350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n98 (net/mptcp/mptcp_diag.c:98)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n197 (net/mptcp/mptcp_diag.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n224 (net/mptcp/mptcp_diag.c:224)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/core.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n10153 (kernel/sched/core.c:10153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n3549 (net/core/sock.c:3549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/net/sock.h?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1744 (include/net/sock.h:1744)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/sockopt.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n930 (net/mptcp/sockopt.c:930)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n224 (net/mptcp/mptcp_diag.c:224)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/inet_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n342 (net/ipv4/inet_diag.c:342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n24 (net/mptcp/mptcp_diag.c:24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n16 (net/mptcp/mptcp_diag.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n125 (net/mptcp/mptcp_diag.c:125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/mptcp/mptcp_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n197 (net/mptcp/mptcp_diag.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/inet_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1179 (net/ipv4/inet_diag.c:1179)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/inet_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1287 (net/ipv4/inet_diag.c:1287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n2268 (net/netlink/af_netlink.c:2268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n2375 (net/netlink/af_netlink.c:2375)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/netlink.h?id=98e95872f2b818c74872d073eaa4c937579d41fc#n330 (include/linux/netlink.h:330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/inet_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1321 (net/ipv4/inet_diag.c:1321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n240 (net/core/sock_diag.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n269 (net/core/sock_diag.c:269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n2548 (net/netlink/af_netlink.c:2548)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/sock_diag.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n280 (net/core/sock_diag.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1913 (net/netlink/af_netlink.c:1913)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/splice.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n915 (fs/splice.c:915)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/splice.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n967 (fs/splice.c:967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/splice.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1155 (fs/splice.c:1155)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/splice.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1101 (fs/splice.c:1101)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/splice.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1207 (fs/splice.c:1207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1254 (fs/read_write.c:1254)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1322 (fs/read_write.c:1322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1308 (fs/read_write.c:1308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/read_write.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n1308 (fs/read_write.c:1308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=98e95872f2b818c74872d073eaa4c937579d41fc#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=98e95872f2b818c74872d073eaa4c937579d41fc (98e95872f2b8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=98e95872f2b818c74872d073eaa4c937579d41fc (98e95872f2b8)