# SYZBOT-670c11fba80a72c5 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in xfrm_get_policy

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=670c11fba80a72c50a6a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f10e0010fae8174dc20bdc872bcaa85baa925cb7 (net: xfrm: Add '_rcu' tag for rcu protected pointer in netns_xfrm)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f10e0010fae8174dc20bdc872bcaa85baa925cb7 (net: xfrm: Add '_rcu' tag for rcu protected pointer in netns_xfrm)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1080 (net/xfrm/xfrm_user.c:1080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2691 (net/xfrm/xfrm_user.c:2691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n5162 (kernel/locking/lockdep.c:5162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1080 (net/xfrm/xfrm_user.c:1080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1922 (net/xfrm/xfrm_user.c:1922)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2684 (net/xfrm/xfrm_user.c:2684)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2485 (net/netlink/af_netlink.c:2485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2692 (net/xfrm/xfrm_user.c:2692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1310 (net/netlink/af_netlink.c:1310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1336 (net/netlink/af_netlink.c:1336)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n1925 (net/netlink/af_netlink.c:1925)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n651 (net/socket.c:651)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n661 (net/socket.c:661)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2260 (net/socket.c:2260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2298 (net/socket.c:2298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2307 (net/socket.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2305 (net/socket.c:2305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n2305 (net/socket.c:2305)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae (75e6a83b189c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae (75e6a83b189c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae (75e6a83b189c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae (75e6a83b189c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=75e6a83b189c5edd5c0a5409cfd8de98126a2bae (75e6a83b189c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b9998194591467dc562c23ecefb63af4eff7530b (b99981945914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b9998194591467dc562c23ecefb63af4eff7530b (b99981945914)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=b9998194591467dc562c23ecefb63af4eff7530b (b99981945914)