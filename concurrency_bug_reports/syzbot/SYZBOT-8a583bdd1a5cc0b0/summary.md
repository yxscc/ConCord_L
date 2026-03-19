# SYZBOT-8a583bdd1a5cc0b0 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in mpls_getroute

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8a583bdd1a5cc0b0e068
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6dbb0d97c5096072c78a6abffe393584e57ae945 (mpls: Use rcu_dereference_rtnl() in mpls_route_input_rcu().)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n84 (net/mpls/af_mpls.c:84)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n80 (net/core/rtnetlink.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6961 (net/core/rtnetlink.c:6961)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6865 (kernel/locking/lockdep.c:6865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n84 (net/mpls/af_mpls.c:84)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2381 (net/mpls/af_mpls.c:2381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6964 (net/core/rtnetlink.c:6964)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2534 (net/netlink/af_netlink.c:2534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1313 (net/netlink/af_netlink.c:1313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1883 (net/netlink/af_netlink.c:1883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n712 (net/socket.c:712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n727 (net/socket.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2566 (net/socket.c:2566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2620 (net/socket.c:2620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2709 (net/socket.c:2709)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2736 (net/socket.c:2736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2733 (net/socket.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2733 (net/socket.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n85 (net/mpls/af_mpls.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n80 (net/core/rtnetlink.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6961 (net/core/rtnetlink.c:6961)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6865 (kernel/locking/lockdep.c:6865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n85 (net/mpls/af_mpls.c:85)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mpls/af_mpls.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2381 (net/mpls/af_mpls.c:2381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n6964 (net/core/rtnetlink.c:6964)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2534 (net/netlink/af_netlink.c:2534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1313 (net/netlink/af_netlink.c:1313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1339 (net/netlink/af_netlink.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n1883 (net/netlink/af_netlink.c:1883)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n712 (net/socket.c:712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n727 (net/socket.c:727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2566 (net/socket.c:2566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2620 (net/socket.c:2620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2709 (net/socket.c:2709)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2736 (net/socket.c:2736)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2733 (net/socket.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n2733 (net/socket.c:2733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=5cdb2c77c4c3d36bdee83d9231649941157f8204#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cdb2c77c4c3d36bdee83d9231649941157f8204 (5cdb2c77c4c3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cdb2c77c4c3d36bdee83d9231649941157f8204 (5cdb2c77c4c3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=01f95500a162fca88cefab9ed64ceded5afabc12 (01f95500a162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=01f95500a162fca88cefab9ed64ceded5afabc12 (01f95500a162)