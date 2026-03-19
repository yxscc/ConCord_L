# SYZBOT-160781c745735bb4 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in nft_do_chain

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=160781c745735bb4bebd320eaaf5ecdfa02d23a8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=17a8f31bba7bac8cce4bd12bab50697da96e7710 (netfilter: egress: silence egress hook lockdep splats)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_tables_core.c?id=52a02554673122486ecb36c36387d91cf9544986#n218 (net/netfilter/nf_tables_core.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n72 (net/core/rtnetlink.c:72)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n5593 (net/core/rtnetlink.c:5593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=52a02554673122486ecb36c36387d91cf9544986#n4040 (net/core/dev.c:4040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=52a02554673122486ecb36c36387d91cf9544986#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=52a02554673122486ecb36c36387d91cf9544986#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_tables_core.c?id=52a02554673122486ecb36c36387d91cf9544986#n218 (net/netfilter/nf_tables_core.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nft_chain_filter.c?id=52a02554673122486ecb36c36387d91cf9544986#n306 (net/netfilter/nft_chain_filter.c:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=52a02554673122486ecb36c36387d91cf9544986#n142 (include/linux/netfilter.h:142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/core.c?id=52a02554673122486ecb36c36387d91cf9544986#n619 (net/netfilter/core.c:619)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter_netdev.h?id=52a02554673122486ecb36c36387d91cf9544986#n104 (include/linux/netfilter_netdev.h:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=52a02554673122486ecb36c36387d91cf9544986#n4057 (net/core/dev.c:4057)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/802/mrp.c?id=52a02554673122486ecb36c36387d91cf9544986#n364 (net/802/mrp.c:364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/802/mrp.c?id=52a02554673122486ecb36c36387d91cf9544986#n915 (net/802/mrp.c:915)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/8021q/vlan.c?id=52a02554673122486ecb36c36387d91cf9544986#n121 (net/8021q/vlan.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n3513 (net/core/rtnetlink.c:3513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n3531 (net/core/rtnetlink.c:3531)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n5596 (net/core/rtnetlink.c:5596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n1317 (net/netlink/af_netlink.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n1343 (net/netlink/af_netlink.c:1343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=52a02554673122486ecb36c36387d91cf9544986#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=52a02554673122486ecb36c36387d91cf9544986#n705 (net/socket.c:705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=52a02554673122486ecb36c36387d91cf9544986#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=52a02554673122486ecb36c36387d91cf9544986#n2413 (net/socket.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=52a02554673122486ecb36c36387d91cf9544986#n2467 (net/socket.c:2467)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=52a02554673122486ecb36c36387d91cf9544986#n2496 (net/socket.c:2496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=52a02554673122486ecb36c36387d91cf9544986#n112 (arch/x86/entry/common.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=52a02554673122486ecb36c36387d91cf9544986#n178 (arch/x86/entry/common.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=52a02554673122486ecb36c36387d91cf9544986#n203 (arch/x86/entry/common.c:203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=52a02554673122486ecb36c36387d91cf9544986 (52a025546731)