# SYZBOT-c93adcf77e9a3790 - Syzbot Bug Report

## Title
suspicious RCU usage at ./include/linux/inetdevice.h:LINE (2)

- **Crash Type**: suspicious RCU usage at ./include/linux/inetdevice.h
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=c93adcf77e9a379000da5fe5667aa544e3771354
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e7aadb27a5415e8125834b84a74477bfbee4eff5 (net: igmp: add a missing rcu locking section)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/./include/linux/inetdevice.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n216 (./include/linux/inetdevice.h:216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/lockdep.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n178 (include/linux/lockdep.h:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1316 (kernel/time/timer.c:1316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n315 (include/linux/spinlock.h:315)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n600 (net/ipv4/igmp.c:600)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n4592 (kernel/locking/lockdep.c:4592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/inetdevice.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n216 (include/linux/inetdevice.h:216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n329 (net/ipv4/igmp.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n389 (net/ipv4/igmp.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n432 (net/ipv4/igmp.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n565 (net/ipv4/igmp.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n605 (net/ipv4/igmp.c:605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n722 (net/ipv4/igmp.c:722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n831 (net/ipv4/igmp.c:831)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1326 (kernel/time/timer.c:1326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1363 (kernel/time/timer.c:1363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1666 (kernel/time/timer.c:1666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1692 (kernel/time/timer.c:1692)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n285 (kernel/softirq.c:285)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n365 (kernel/softirq.c:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n405 (kernel/softirq.c:405)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/apic.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n541 (arch/x86/include/asm/apic.h:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n1052 (arch/x86/kernel/apic/apic.c:1052)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n938 (arch/x86/entry/entry_64.S:938)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n2300 (fs/namei.c:2300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n2314 (fs/namei.c:2314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n2568 (fs/namei.c:2568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/namei.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n57 (include/linux/namei.h:57)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n185 (fs/stat.c:185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n3074 (include/linux/fs.h:3074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n337 (fs/stat.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/stat.c?id=255442c93843f52b6891b21d0b485bf2c97f93c3#n333 (fs/stat.c:333)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=255442c93843f52b6891b21d0b485bf2c97f93c3 (255442c93843)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=255442c93843f52b6891b21d0b485bf2c97f93c3 (255442c93843)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=b2fe5fa68642860e7de76167c3111623aa0d5de1 (b2fe5fa68642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=255442c93843f52b6891b21d0b485bf2c97f93c3 (255442c93843)