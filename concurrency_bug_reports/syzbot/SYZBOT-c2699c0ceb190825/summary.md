# SYZBOT-c2699c0ceb190825 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in in6_dump_addrs (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c2699c0ceb190825b2873e642a2c0c38c0471fa4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=67ea41d19d2aad2da2bcaeb7992c4fff9dc28a8f (inet6: expand rcu_read_lock() scope in inet6_dump_addr())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=c3718936ec47ae811a7ce9a618b6cb1cda835bab (ipv6: anycast: complete RCU handling of struct ifacaddr6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/addrconf.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n5317 (net/ipv6/addrconf.c:5317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2338 (net/netlink/af_netlink.c:2338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2265 (net/netlink/af_netlink.c:2265)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/addrconf.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n5279 (net/ipv6/addrconf.c:5279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n6712 (kernel/locking/lockdep.c:6712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/addrconf.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n5317 (net/ipv6/addrconf.c:5317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv6/addrconf.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n5428 (net/ipv6/addrconf.c:5428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2266 (net/netlink/af_netlink.c:2266)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2374 (net/netlink/af_netlink.c:2374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/netlink.h?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n340 (include/linux/netlink.h:340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n6555 (net/core/rtnetlink.c:6555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2547 (net/netlink/af_netlink.c:2547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n1335 (net/netlink/af_netlink.c:1335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n1361 (net/netlink/af_netlink.c:1361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n1902 (net/netlink/af_netlink.c:1902)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n730 (net/socket.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n745 (net/socket.c:745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2584 (net/socket.c:2584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2638 (net/socket.c:2638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97#n2667 (net/socket.c:2667)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97 (f8cbf6bde4c8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97 (f8cbf6bde4c8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f8cbf6bde4c8d5d32330bcceafa7b139fec89f97 (f8cbf6bde4c8)