# SYZBOT-3d9866419b4aa8f9 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in xfrm_set_default

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3d9866419b4aa8f985d6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=93ec1320b0170d7a207eda2d119c669b673401ed (xfrm: fix rcu lock in xfrm_notify_userpolicy())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=88d0adb5f13b1c52fbb7d755f6f79db18c2f0c2c (xfrm: notify default policy on update)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1157 (net/xfrm/xfrm_user.c:1157)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2928 (net/xfrm/xfrm_user.c:2928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1157 (net/xfrm/xfrm_user.c:1157)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1991 (net/xfrm/xfrm_user.c:1991)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2017 (net/xfrm/xfrm_user.c:2017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2907 (net/xfrm/xfrm_user.c:2907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2504 (net/netlink/af_netlink.c:2504)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/xfrm/xfrm_user.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2929 (net/xfrm/xfrm_user.c:2929)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1314 (net/netlink/af_netlink.c:1314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1340 (net/netlink/af_netlink.c:1340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n1929 (net/netlink/af_netlink.c:1929)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n704 (net/socket.c:704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2409 (net/socket.c:2409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2463 (net/socket.c:2463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n2492 (net/socket.c:2492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=1f77990c4b7960a82d599567c586ceb8289f71ed#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f77990c4b7960a82d599567c586ceb8289f71ed (1f77990c4b79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5a5d008887b47f4d6ad98ff4b841313f892fcdee (5a5d008887b4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bc5aa70f26995791074a00da8b57ead3a9c1a646 (bc5aa70f2699)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bc5aa70f26995791074a00da8b57ead3a9c1a646 (bc5aa70f2699)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e90f9946ba2858ebca541c15378f5290bf2184fb (e90f9946ba28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e90f9946ba2858ebca541c15378f5290bf2184fb (e90f9946ba28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e90f9946ba2858ebca541c15378f5290bf2184fb (e90f9946ba28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e90f9946ba2858ebca541c15378f5290bf2184fb (e90f9946ba28)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=83fa5857d812b46010841c677a90a3f858c2c838 (83fa5857d812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f77990c4b7960a82d599567c586ceb8289f71ed (1f77990c4b79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f77990c4b7960a82d599567c586ceb8289f71ed (1f77990c4b79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f77990c4b7960a82d599567c586ceb8289f71ed (1f77990c4b79)