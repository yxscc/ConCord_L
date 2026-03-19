# SYZBOT-a834b993b63ed439 - Syzbot Bug Report

## Title
KCSAN: data-race in netlink_getname / netlink_insert (4)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a834b993b63ed43938194af3accb08c0a5042877
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c1bb9484e3b05166880da8574504156ccbd0549e (netlink: annotate data races around nlk->portid)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n583 (net/netlink/af_netlink.c:583)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n856 (net/netlink/af_netlink.c:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n1895 (net/netlink/af_netlink.c:1895)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n734 (net/socket.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2476 (net/socket.c:2476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2530 (net/socket.c:2530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2559 (net/socket.c:2559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2568 (net/socket.c:2568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2566 (net/socket.c:2566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2566 (net/socket.c:2566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n1144 (net/netlink/af_netlink.c:1144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2026 (net/socket.c:2026)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2041 (net/socket.c:2041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2038 (net/socket.c:2038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n2038 (net/socket.c:2038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a (7bf70dbb1882)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e8f60cd7db24f94f2dbed6bec30dd16a68fc0828 (e8f60cd7db24)