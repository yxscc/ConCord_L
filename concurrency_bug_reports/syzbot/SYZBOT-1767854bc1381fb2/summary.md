# SYZBOT-1767854bc1381fb2 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in report_sock_error

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=1767854bc1381fb23c9214bd46b992385435443e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a1211bf9a7774706722ba3b18c6157d980319f79 (sched: etf: do not assume all sockets are full blown)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_etf.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n141 (net/sched/sch_etf.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n382 (mm/kasan/report.c:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n511 (mm/kasan/report.c:511)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n625 (mm/kasan/common.c:625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_etf.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n141 (net/sched/sch_etf.c:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_etf.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n170 (net/sched/sch_etf.c:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n3710 (net/core/dev.c:3710)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n4021 (net/core/dev.c:4021)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/neighbour.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n499 (include/net/neighbour.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/neighbour.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n508 (include/net/neighbour.h:508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n117 (net/ipv6/ip6_output.c:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n143 (net/ipv6/ip6_output.c:143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n153 (net/ipv6/ip6_output.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n296 (include/linux/netfilter.h:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n176 (net/ipv6/ip6_output.c:176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/dst.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n435 (include/net/dst.h:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n307 (include/linux/netfilter.h:307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n301 (include/linux/netfilter.h:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/ip6_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n280 (net/ipv6/ip6_output.c:280)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/tcp_ipv6.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n521 (net/ipv6/tcp_ipv6.c:521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/tcp_output.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n3916 (net/ipv4/tcp_output.c:3916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_connection_sock.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n669 (net/ipv4/inet_connection_sock.c:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/inet_connection_sock.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n763 (net/ipv4/inet_connection_sock.c:763)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1405 (kernel/time/timer.c:1405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1450 (kernel/time/timer.c:1450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1774 (kernel/time/timer.c:1774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1741 (kernel/time/timer.c:1741)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1787 (kernel/time/timer.c:1787)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n292 (kernel/softirq.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n373 (kernel/softirq.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n413 (kernel/softirq.c:413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/apic.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n546 (arch/x86/include/asm/apic.h:546)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n1140 (arch/x86/kernel/apic/apic.c:1140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ae83d0b416db002fe95601e7f97f64b59514d936#n829 (arch/x86/entry/entry_64.S:829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/crypto/des.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n792 (lib/crypto/des.c:792)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/cipher.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n75 (crypto/cipher.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/cipher.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n82 (crypto/cipher.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/ccm.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n830 (crypto/ccm.c:830)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/shash.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n119 (crypto/shash.c:119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/shash.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n246 (crypto/shash.c:246)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/crypto/hash.h?id=ae83d0b416db002fe95601e7f97f64b59514d936#n547 (include/crypto/hash.h:547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/algif_hash.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n102 (crypto/algif_hash.c:102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n652 (net/socket.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n672 (net/socket.c:672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2362 (net/socket.c:2362)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2416 (net/socket.c:2416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2506 (net/socket.c:2506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2535 (net/socket.c:2535)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2532 (net/socket.c:2532)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n2532 (net/socket.c:2532)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ae83d0b416db002fe95601e7f97f64b59514d936#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae83d0b416db002fe95601e7f97f64b59514d936 (ae83d0b416db)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=10395e99f4a6f67d53b89f143f610ee954c24531 (10395e99f4a6)