# SYZBOT-f073827c08c09a63 - Syzbot Bug Report

## Title
KCSAN: data-race in ____sys_sendmsg / do_ipv6_setsockopt

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f073827c08c09a63c05dfef10a02576fe4196a43
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1ded5e5a5931bb8b31e15b63b655fe232e3416b2 (net: annotate data-races around sock->ops)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n491 (net/ipv6/ipv6_sockglue.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ipv6_sockglue.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n1012 (net/ipv6/ipv6_sockglue.c:1012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/udp.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n1690 (net/ipv6/udp.c:1690)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n3663 (net/core/sock.c:3663)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2273 (net/socket.c:2273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2284 (net/socket.c:2284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2281 (net/socket.c:2281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2281 (net/socket.c:2281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n724 (net/socket.c:724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n747 (net/socket.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2503 (net/socket.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2557 (net/socket.c:2557)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2643 (net/socket.c:2643)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2672 (net/socket.c:2672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2669 (net/socket.c:2669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n2669 (net/socket.c:2669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=4c605260bc60347d3d5601900704cb22b0b2efec#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4c605260bc60347d3d5601900704cb22b0b2efec (4c605260bc60)