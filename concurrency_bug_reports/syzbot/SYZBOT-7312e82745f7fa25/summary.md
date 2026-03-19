# SYZBOT-7312e82745f7fa25 - Syzbot Bug Report

## Title
KCSAN: data-race in l2tp_tunnel_del_work / sk_common_release (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7312e82745f7fa2526db
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7a29f6bf60f2590fe5e9c4decb451e19afad2bcf (l2tp: avoid one data-race in l2tp_tunnel_del_work())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n2092 (include/net/sock.h:2092)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n2118 (include/net/sock.h:2118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n4004 (net/core/sock.c:4004)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/udp.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n325 (include/net/udp.h:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n437 (net/ipv4/af_inet.c:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n487 (net/ipv6/af_inet6.c:487)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n662 (net/socket.c:662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n1455 (net/socket.c:1455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n468 (fs/file_table.c:468)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n496 (fs/file_table.c:496)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n233 (kernel/task_work.c:233)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/resume_user_mode.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n50 (include/linux/resume_user_mode.h:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n44 (kernel/entry/common.c:44)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n75 (kernel/entry/common.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/irq-entry-common.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n226 (include/linux/irq-entry-common.h:226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/irq-entry-common.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n256 (include/linux/irq-entry-common.h:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n159 (include/linux/entry-common.h:159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n194 (include/linux/entry-common.h:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n100 (arch/x86/entry/syscall_64.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/l2tp/l2tp_core.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n1418 (net/l2tp/l2tp_core.c:1418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n3257 (kernel/workqueue.c:3257)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n3340 (kernel/workqueue.c:3340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n3421 (kernel/workqueue.c:3421)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n463 (kernel/kthread.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n158 (arch/x86/kernel/process.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef#n246 (arch/x86/entry/entry_64.S:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d3eeb99bbc99cc5eb94a4a75ed4415a0272254ef (d3eeb99bbc99)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3609fa95fb0f2c1b099e69e56634edb8fc03f87c (3609fa95fb0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aacb0a6d604ac9953b261963efe25ae7521b7c58 (aacb0a6d604a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d26143bb38e2546fe6f8c9860c13a88146ce5dd6 (d26143bb38e2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8f0b4cce4481fb22653697cced8d0d04027cb1e8 (8f0b4cce4481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cc3ee4ba57b76deefb52aee5f57a46dc07bda9f7 (cc3ee4ba57b7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1c64efcb083c48c85227cb4d72ab137feef2cdac (1c64efcb083c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1f4a222b0e334540343fbb5d3eac4584a6bfe180 (1f4a222b0e33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0739473694c4878513031006829f1030ec850bc2 (0739473694c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd5a0afbdf8033dc83786315d63f8b325bdba2fd (cd5a0afbdf80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7f7072574127c9e971cad83a0274e86f6275c0d5 (7f7072574127)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=30d4efb2f5a515a60fe6b0ca85362cbebea21e2f (30d4efb2f5a5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe (cec1e6e5d1ab)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8b789f2b7602a818e7c7488c74414fae21392b63 (8b789f2b7602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=352af6a011d586ff042db4b2d1f7421875eb8a14 (352af6a011d5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ec2df4364666a96e7868b7257bc7235bae263dcb (ec2df4364666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=733923397fd95405a48f165c9b1fbc8c4b0a4681 (733923397fd9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aef17cb3d3c43854002956f24c24ec8e1a0e3546 (aef17cb3d3c4)