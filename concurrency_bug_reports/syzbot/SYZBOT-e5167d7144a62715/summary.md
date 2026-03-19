# SYZBOT-e5167d7144a62715 - Syzbot Bug Report

## Title
KASAN: slab-use-after-free Read in ip_skb_dst_mtu

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e5167d7144a62715044c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=18685451fc4e546fc0e718580d32df3c0e5c8272 (inet: inet_defrag: prevent sk release while still in use)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fe46a7dd189e25604716c03576d05ac8a5209743 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git fe46a7dd189e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fe46a7dd189e25604716c03576d05ac8a5209743 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git fe46a7dd189e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=e30cef001da259e8df354b813015d0e5acc08740 (net)
- Fix: https://github.com/fbq/linux/commit/dd85149da01f7c0e43e350cfdada1ded34c8ea54 (https://github.com/fbq/linux.git rcu-exp.2024.01.29b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=c381c89de18015fab265d18d2fa2f30b395be216 (https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git stable)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=8ffc8b1bbd505e27e2c8439d326b6059c906c9dd (https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3aaa8ce7a3350d95b241046ae2401103a4384ba2 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3aaa8ce7a3350d95b241046ae2401103a4384ba2 (https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git master)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n2823 (include/net/sock.h:2823)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n499 (include/net/ip.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n377 (mm/kasan/report.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n488 (mm/kasan/report.c:488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n601 (mm/kasan/report.c:601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/sock.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n2823 (include/net/sock.h:2823)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/ip.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n499 (include/net/ip.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_output.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n306 (net/ipv4/ip_output.c:306)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n442 (drivers/net/ipvlan/ipvlan_core.c:442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n540 (drivers/net/ipvlan/ipvlan_core.c:540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n602 (drivers/net/ipvlan/ipvlan_core.c:602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_core.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n668 (drivers/net/ipvlan/ipvlan_core.c:668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/ipvlan/ipvlan_main.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n222 (drivers/net/ipvlan/ipvlan_main.c:222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n4989 (include/linux/netdevice.h:4989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netdevice.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n5003 (include/linux/netdevice.h:5003)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n3547 (net/core/dev.c:3547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n3563 (net/core/dev.c:3563)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n342 (net/sched/sch_generic.c:342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n407 (net/sched/sch_generic.c:407)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/sched/sch_generic.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n415 (net/sched/sch_generic.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/pkt_sched.h?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n125 (include/net/pkt_sched.h:125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n5197 (net/core/dev.c:5197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7#n553 (kernel/softirq.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=805d849d7c3cc1f38efefd48b2480d62b7b5dcb7 (805d849d7c3c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=2a770cdc4382b457ca3d43d03f0f0064f905a0d0 (2a770cdc4382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d662c5b3ce6dbed9d0991bc83001bbcc4a9bc2f8 (d662c5b3ce6d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fe46a7dd189e25604716c03576d05ac8a5209743 (fe46a7dd189e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fe46a7dd189e25604716c03576d05ac8a5209743 (fe46a7dd189e)