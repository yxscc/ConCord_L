# SYZBOT-edf5475347eb87e0 - Syzbot Bug Report

## Title
KCSAN: data-race in netlink_setsockopt / netlink_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=edf5475347eb87e0f35f174cf98bd390ef553820
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8fe08d70a2b61b35a0a1235c78cf321e7528351f (netlink: convert nlk->flags to atomic flags)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2263 (net/socket.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2274 (net/socket.c:2274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n2271 (net/socket.c:2271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cacc6e22932f373a91d7be55a9b992dc77f4c59b (cacc6e22932f)