# SYZBOT-ae656b983f53750e - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in ipmr_rtm_dumplink

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=ae656b983f53750e00215f8dfba4427e23f6ea95
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0fcae3c8b1b32d79cb4bbf841023757358fb0413 (ipmr: fix a lockdep splat in ipmr_rtm_dumplink())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ipmr.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n84 (net/ipv4/ipmr.c:84)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2223 (net/netlink/af_netlink.c:2223)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ipmr.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n84 (net/ipv4/ipmr.c:84)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ipmr.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n82 (net/ipv4/ipmr.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ipmr.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2756 (net/ipv4/ipmr.c:2756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/ipmr.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2866 (net/ipv4/ipmr.c:2866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2275 (net/netlink/af_netlink.c:2275)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2380 (net/netlink/af_netlink.c:2380)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/netlink.h?id=c83bc86a0596f88958a4279e2558e65c7332169a#n245 (include/linux/netlink.h:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/rtnetlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n6046 (net/core/rtnetlink.c:6046)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2501 (net/netlink/af_netlink.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n1319 (net/netlink/af_netlink.c:1319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n1345 (net/netlink/af_netlink.c:1345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n1921 (net/netlink/af_netlink.c:1921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n714 (net/socket.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n734 (net/socket.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2489 (net/socket.c:2489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2543 (net/socket.c:2543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2629 (net/socket.c:2629)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2658 (net/socket.c:2658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2655 (net/socket.c:2655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n2655 (net/socket.c:2655)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=c83bc86a0596f88958a4279e2558e65c7332169a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c83bc86a0596f88958a4279e2558e65c7332169a (c83bc86a0596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c83bc86a0596f88958a4279e2558e65c7332169a (c83bc86a0596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c83bc86a0596f88958a4279e2558e65c7332169a (c83bc86a0596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c83bc86a0596f88958a4279e2558e65c7332169a (c83bc86a0596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=ebeae54d3a77e2f6b6b4e18a31bb9a0f7cbff238 (ebeae54d3a77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=ebeae54d3a77e2f6b6b4e18a31bb9a0f7cbff238 (ebeae54d3a77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=ebeae54d3a77e2f6b6b4e18a31bb9a0f7cbff238 (ebeae54d3a77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5d04b0b634bb4739f421a1a1a62d666a69cefb10 (5d04b0b634bb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5d04b0b634bb4739f421a1a1a62d666a69cefb10 (5d04b0b634bb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aab35c3d5112df6e329a1a5a5a1881e5c4ca3821 (aab35c3d5112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aab35c3d5112df6e329a1a5a5a1881e5c4ca3821 (aab35c3d5112)