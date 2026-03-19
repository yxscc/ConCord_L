# SYZBOT-3cc3a12efa69aa6f - Syzbot Bug Report

## Title
KCSAN: data-race in register_netdevice / type_show (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=3cc3a12efa69aa6f0e9dd6faec52663ea8020bc0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cc26c2661fefea215f41edb665193324a5f99021 (net: fix data-race in dev_isalive())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n10050 (net/core/dev.c:10050)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wan/lapbether.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n414 (drivers/net/wan/lapbether.c:414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wan/lapbether.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n456 (drivers/net/wan/lapbether.c:456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n87 (kernel/notifier.c:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n455 (kernel/notifier.c:455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n8607 (net/core/dev.c:8607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2780 (net/core/rtnetlink.c:2780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n3546 (net/core/rtnetlink.c:3546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n3593 (net/core/rtnetlink.c:3593)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n6089 (net/core/rtnetlink.c:6089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2501 (net/netlink/af_netlink.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/rtnetlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n6107 (net/core/rtnetlink.c:6107)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n1319 (net/netlink/af_netlink.c:1319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n1345 (net/netlink/af_netlink.c:1345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n1921 (net/netlink/af_netlink.c:1921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n734 (net/socket.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2119 (net/socket.c:2119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2131 (net/socket.c:2131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2127 (net/socket.c:2127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2127 (net/socket.c:2127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net-sysfs.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n38 (net/core/net-sysfs.c:38)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net-sysfs.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n50 (net/core/net-sysfs.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net-sysfs.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n112 (net/core/net-sysfs.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/base/core.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2095 (drivers/base/core.c:2095)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/sysfs/file.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n59 (fs/sysfs/file.c:59)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n162 (fs/kernfs/file.c:162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/seq_file.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n230 (fs/seq_file.c:230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/kernfs/file.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n235 (fs/kernfs/file.c:235)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n2052 (include/linux/fs.h:2052)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n401 (fs/read_write.c:401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n482 (fs/read_write.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n620 (fs/read_write.c:620)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n630 (fs/read_write.c:630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n628 (fs/read_write.c:628)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n628 (fs/read_write.c:628)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=462abc9de7a13d90c5dcb81f440465041d06ba75#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=462abc9de7a13d90c5dcb81f440465041d06ba75 (462abc9de7a1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b13baccc3850ca8b8cccbf8ed9912dbaa0fdf7f3 (b13baccc3850)