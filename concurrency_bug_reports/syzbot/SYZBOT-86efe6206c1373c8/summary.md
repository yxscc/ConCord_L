# SYZBOT-86efe6206c1373c8 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in nf_ct_iterate_cleanup (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=86efe6206c1373c8a7cc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3066820034b5dd4e89bd74a7739c51c2d6f5e554 (rcu: Reject RCU_LOCKDEP_WARN() false positives)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n9119 (kernel/sched/core.c:9119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1066 (net/ipv4/devinet.c:1066)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n96 (lib/dump_stack.c:96)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n9119 (kernel/sched/core.c:9119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_conntrack_core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2234 (net/netfilter/nf_conntrack_core.c:2234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_conntrack_core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2256 (net/netfilter/nf_conntrack_core.c:2256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_conntrack_core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2344 (net/netfilter/nf_conntrack_core.c:2344)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_conntrack_core.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2328 (net/netfilter/nf_conntrack_core.c:2328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netfilter/nf_nat_masquerade.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n88 (net/netfilter/nf_nat_masquerade.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2122 (net/core/dev.c:2122)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2134 (net/core/dev.c:2134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n2148 (net/core/dev.c:2148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n8834 (net/core/dev.c:8834)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n8870 (net/core/dev.c:8870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/devinet.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1142 (net/ipv4/devinet.c:1142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n971 (net/ipv4/af_inet.c:971)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1087 (net/socket.c:1087)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1214 (net/socket.c:1214)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1069 (fs/ioctl.c:1069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ioctl.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n1055 (fs/ioctl.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=3dbdb38e286903ec220aaf1fb29a8d94297da246#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3dbdb38e286903ec220aaf1fb29a8d94297da246 (3dbdb38e2869)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cba5e97280f53ec7feb656fcdf0ec00a5c6dd539 (cba5e97280f5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9d32fa5d74b148b1cba262c0c24b9a27a910909b (9d32fa5d74b1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d2b6f8a179194de0ffc4886ffc2c4358d86047b8 (d2b6f8a17919)