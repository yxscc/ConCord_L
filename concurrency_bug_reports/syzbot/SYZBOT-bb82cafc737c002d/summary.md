# SYZBOT-bb82cafc737c002d - Syzbot Bug Report

## Title
linux-next boot error: WARNING: suspicious RCU usage in bpq_device_event

- **Crash Type**: linux-next boot error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bb82cafc737c002d11ca
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=95f59bf88bb75281cc626e283ecefdd5d5641427 (drivers: net: hamradio: Fix suspicious RCU usage warning in bpqether.c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/hamradio/bpqether.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n149 (drivers/net/hamradio/bpqether.c:149)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/hamradio/bpqether.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n149 (drivers/net/hamradio/bpqether.c:149)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/net/hamradio/bpqether.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n538 (drivers/net/hamradio/bpqether.c:538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/notifier.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2016 (net/core/dev.c:2016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2001 (net/core/dev.c:2001)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2028 (net/core/dev.c:2028)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2042 (net/core/dev.c:2042)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n8279 (net/core/dev.c:8279)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n8317 (net/core/dev.c:8317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2605 (net/core/rtnetlink.c:2605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n3273 (net/core/rtnetlink.c:3273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n3398 (net/core/rtnetlink.c:3398)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/rtnetlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n5461 (net/core/rtnetlink.c:5461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2469 (net/netlink/af_netlink.c:2469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n1303 (net/netlink/af_netlink.c:1303)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n1329 (net/netlink/af_netlink.c:1329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/netlink/af_netlink.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n1918 (net/netlink/af_netlink.c:1918)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n652 (net/socket.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n672 (net/socket.c:672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2352 (net/socket.c:2352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2406 (net/socket.c:2406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/socket.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n2439 (net/socket.c:2439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=c9529331c7a22b8eb7eb03e1e0e221d0f58b43de (c9529331c7a2)