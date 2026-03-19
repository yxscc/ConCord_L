# SYZBOT-16bae128392924ec - Syzbot Bug Report

## Title
KCSAN: data-race in netlink_recvmsg / netlink_recvmsg (6)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=16bae128392924ecea069e9247ddf3741f6ceb71
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a1865f2e7d10dde00d35a2122b38d2e469ae67ed (netlink: annotate lockless accesses to nlk->max_recvmsg_len)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1988 (net/netlink/af_netlink.c:1988)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1017 (net/socket.c:1017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1038 (net/socket.c:1038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2194 (net/socket.c:2194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2212 (net/socket.c:2212)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2208 (net/socket.c:2208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2208 (net/socket.c:2208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1989 (net/netlink/af_netlink.c:1989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1017 (net/socket.c:1017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n1038 (net/socket.c:1038)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2720 (net/socket.c:2720)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2762 (net/socket.c:2762)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2856 (net/socket.c:2856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2935 (net/socket.c:2935)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2958 (net/socket.c:2958)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n2951 (net/socket.c:2951)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=5a57b48fdfcb1e196292665d87fac46180344f8a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5a57b48fdfcb1e196292665d87fac46180344f8a (5a57b48fdfcb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9c1bec9c0b08abeac72ed6214b723adc224013bf (9c1bec9c0b08)