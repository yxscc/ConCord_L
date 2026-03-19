# SYZBOT-f12e3809177b5c9f - Syzbot Bug Report

## Title
KCSAN: data-race in virtnet_poll / virtnet_stats (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f12e3809177b5c9f47e489def3ca062b588227f4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=61217d8f6360437329af1b16b8bbd9143167718d (virtio_net: use u64_stats_t infra to avoid data-races)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/virtio_net.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2102 (drivers/net/virtio_net.c:2102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/virtio_net.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2148 (drivers/net/virtio_net.c:2148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n6527 (net/core/dev.c:6527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n6594 (net/core/dev.c:6594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n6727 (net/core/dev.c:6727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n553 (kernel/softirq.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n427 (kernel/softirq.c:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n632 (kernel/softirq.c:632)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n644 (kernel/softirq.c:644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/irq.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n247 (arch/x86/kernel/irq.c:247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n636 (arch/x86/include/asm/idtentry.h:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kcov.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n306 (kernel/kcov.c:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/jbd2/transaction.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1174 (fs/jbd2/transaction.c:1174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/jbd2/transaction.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1239 (fs/jbd2/transaction.c:1239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/ext4_jbd2.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n241 (fs/ext4/ext4_jbd2.c:241)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n5745 (fs/ext4/inode.c:5745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n5919 (fs/ext4/inode.c:5919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n299 (fs/ext4/inode.c:299)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n664 (fs/inode.c:664)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1775 (fs/inode.c:1775)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/inode.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1801 (fs/inode.c:1801)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n4405 (fs/namei.c:4405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n4446 (fs/namei.c:4446)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n4444 (fs/namei.c:4444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n4444 (fs/namei.c:4444)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/virtio_net.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2564 (drivers/net/virtio_net.c:2564)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n10511 (net/core/dev.c:10511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1261 (net/core/rtnetlink.c:1261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1867 (net/core/rtnetlink.c:1867)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2240 (net/core/rtnetlink.c:2240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2266 (net/netlink/af_netlink.c:2266)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1992 (net/netlink/af_netlink.c:1992)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1027 (net/socket.c:1027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n1049 (net/socket.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2760 (net/socket.c:2760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2802 (net/socket.c:2802)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2832 (net/socket.c:2832)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2842 (net/socket.c:2842)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2839 (net/socket.c:2839)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n2839 (net/socket.c:2839)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=8018e02a87031a5e8afcbd9d35133edd520076bb#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8018e02a87031a5e8afcbd9d35133edd520076bb (8018e02a8703)