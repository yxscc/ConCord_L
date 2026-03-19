# SYZBOT-d74a3c08a93546e5 - Syzbot Bug Report

## Title
KCSAN: data-race in igmp_ifc_event / igmp_ifc_timer_expire

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=d74a3c08a93546e504f5ad18a82f7c08191326cf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a2b285e7e103d4d6c6ed3e5052a0ff74a5d7f15 (net: igmp: fix data-race in igmp_ifc_timer_expire())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n821 (net/ipv4/igmp.c:821)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1356 (net/ipv4/igmp.c:1356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1461 (net/ipv4/igmp.c:1461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2199 (net/ipv4/igmp.c:2199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2218 (net/ipv4/igmp.c:2218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1285 (net/ipv4/ip_sockglue.c:1285)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_sockglue.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1423 (net/ipv4/ip_sockglue.c:1423)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n3657 (net/ipv4/tcp.c:3657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/sock.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n3362 (net/core/sock.c:3362)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2159 (net/socket.c:2159)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2170 (net/socket.c:2170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2167 (net/socket.c:2167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2167 (net/socket.c:2167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n808 (net/ipv4/igmp.c:808)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1419 (kernel/time/timer.c:1419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1464 (kernel/time/timer.c:1464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1732 (kernel/time/timer.c:1732)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1745 (kernel/time/timer.c:1745)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n558 (kernel/softirq.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n432 (kernel/softirq.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n636 (kernel/softirq.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1100 (arch/x86/kernel/apic/apic.c:1100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n638 (arch/x86/include/asm/idtentry.h:638)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2646 (kernel/printk/printk.c:2646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2174 (kernel/printk/printk.c:2174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2185 (kernel/printk/printk.c:2185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk_safe.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n392 (kernel/printk/printk_safe.c:392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/printk/printk.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2216 (kernel/printk/printk.c:2216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/selinux/hooks.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n6041 (security/selinux/hooks.c:6041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/security/security.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2070 (security/security.c:2070)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n703 (net/socket.c:703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n723 (net/socket.c:723)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2392 (net/socket.c:2392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2446 (net/socket.c:2446)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2475 (net/socket.c:2475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2484 (net/socket.c:2484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2482 (net/socket.c:2482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n2482 (net/socket.c:2482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=85a90500f9a1717c4e142ce92e6c1cb1a339ec78 (85a90500f9a1)