# SYZBOT-9a8f8bfcc56e8578 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in ovs_flow_tbl_masks_cache_resize

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9a8f8bfcc56e8578016c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fea07a487c6dd422dc8837237c9d2bc7c33119af (net: openvswitch: silence suspicious RCU usage warning)
- Fix: https://github.com/chaudron/kernel_net/commit/4d6bfc26694d7728eab50c212e66c1731912b269 (https://github.com/chaudron/kernel_net.git ovs_syzbot)
- Fix: https://github.com/chaudron/kernel_net/commit/4d6bfc26694d7728eab50c212e66c1731912b269 (https://github.com/chaudron/kernel_net.git ovs_syzbot)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/openvswitch/flow_table.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n393 (net/openvswitch/flow_table.c:393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/genetlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n810 (net/netlink/genetlink.c:810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/openvswitch/flow_table.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n393 (net/openvswitch/flow_table.c:393)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/openvswitch/datapath.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n1616 (net/openvswitch/datapath.c:1616)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/openvswitch/datapath.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n1706 (net/openvswitch/datapath.c:1706)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/genetlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n739 (net/netlink/genetlink.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/genetlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n783 (net/netlink/genetlink.c:783)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/genetlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n800 (net/netlink/genetlink.c:800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/genetlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n811 (net/netlink/genetlink.c:811)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n1304 (net/netlink/af_netlink.c:1304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n1330 (net/netlink/af_netlink.c:1330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/netlink/af_netlink.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n651 (net/socket.c:651)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n671 (net/socket.c:671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n2353 (net/socket.c:2353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n2407 (net/socket.c:2407)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/socket.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n2440 (net/socket.c:2440)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/common.c?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=6daa1da4e262b0cd52ef0acc1989ff22b5540264 (6daa1da4e262)