# SYZBOT-886b6267d3e2beef - Syzbot Bug Report

## Title
KCSAN: data-race in fib_release_info / fib_table_lookup

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=886b6267d3e2beefff39c81bcb27d8f63d92cfe5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fce92af1c29d90184dfec638b5738831097d66e9 (ipv4: annotate data-races around fi->fib_dead)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_semantics.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n281 (net/ipv4/fib_semantics.c:281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1777 (net/ipv4/fib_trie.c:1777)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1106 (net/ipv4/fib_frontend.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1317 (net/ipv4/fib_frontend.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_frontend.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1448 (net/ipv4/fib_frontend.c:1448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n93 (kernel/notifier.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n388 (kernel/notifier.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n432 (net/ipv4/devinet.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n469 (net/ipv4/devinet.c:469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n322 (net/ipv4/devinet.c:322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1606 (net/ipv4/devinet.c:1606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n93 (kernel/notifier.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n461 (kernel/notifier.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1962 (net/core/dev.c:1962)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2037 (net/core/dev.c:2037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n8673 (net/core/dev.c:8673)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2837 (net/core/rtnetlink.c:2837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n3177 (net/core/rtnetlink.c:3177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n6445 (net/core/rtnetlink.c:6445)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2549 (net/netlink/af_netlink.c:2549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n6463 (net/core/rtnetlink.c:6463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1365 (net/netlink/af_netlink.c:1365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1914 (net/netlink/af_netlink.c:1914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n748 (net/socket.c:748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1129 (net/socket.c:1129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n860 (fs/read_write.c:860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n933 (fs/read_write.c:933)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n976 (fs/read_write.c:976)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1049 (fs/read_write.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1046 (fs/read_write.c:1046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1046 (fs/read_write.c:1046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n1585 (net/ipv4/fib_trie.c:1585)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip_fib.h?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n383 (include/net/ip_fib.h:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2751 (net/ipv4/route.c:2751)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2641 (net/ipv4/route.c:2641)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/route.h?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n134 (include/net/route.h:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/route.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2869 (net/ipv4/route.c:2869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n61 (drivers/net/wireguard/socket.c:61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n175 (drivers/net/wireguard/socket.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/socket.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n200 (drivers/net/wireguard/socket.c:200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n40 (drivers/net/wireguard/send.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/send.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n51 (drivers/net/wireguard/send.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2600 (kernel/workqueue.c:2600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n2751 (kernel/workqueue.c:2751)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n145 (arch/x86/kernel/process.c:145)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2dde18cd1d8fac735875f2e4987f11817cc0bc2c (2dde18cd1d8f)