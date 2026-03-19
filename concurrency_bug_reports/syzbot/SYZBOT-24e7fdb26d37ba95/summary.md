# SYZBOT-24e7fdb26d37ba95 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in __alloc_skb (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=24e7fdb26d37ba956d9b7bec2663bfbbdda0930d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d836f5c69d87473ff65c06a6123e5b2cf5e56f5b (net-backports: net: rtnetlink: validate IFLA_MTU attribute in rtnl_create_link())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/string.h?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n365 (include/linux/string.h:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n238 (net/core/skbuff.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n374 (mm/kasan/report.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n506 (mm/kasan/report.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n639 (mm/kasan/common.c:639)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n185 (mm/kasan/generic.c:185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n192 (mm/kasan/generic.c:192)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n108 (mm/kasan/common.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/string.h?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n365 (include/linux/string.h:365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/skbuff.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n238 (net/core/skbuff.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/skbuff.h?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1049 (include/linux/skbuff.h:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n361 (net/ipv4/igmp.c:361)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n442 (net/ipv4/igmp.c:442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n575 (net/ipv4/igmp.c:575)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n712 (net/ipv4/igmp.c:712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/igmp.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n809 (net/ipv4/igmp.c:809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1404 (kernel/time/timer.c:1404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1449 (kernel/time/timer.c:1449)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1773 (kernel/time/timer.c:1773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1740 (kernel/time/timer.c:1740)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1786 (kernel/time/timer.c:1786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n292 (kernel/softirq.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n373 (kernel/softirq.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n413 (kernel/softirq.c:413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/apic.h?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n536 (arch/x86/include/asm/apic.h:536)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1137 (arch/x86/kernel/apic/apic.c:1137)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n829 (arch/x86/entry/entry_64.S:829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n360 (mm/mmap.c:360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n426 (mm/mmap.c:426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n666 (mm/mmap.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1807 (mm/mmap.c:1807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1555 (mm/mmap.c:1555)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n2338 (include/linux/mm.h:2338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n506 (mm/util.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n1607 (mm/mmap.c:1607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/sys_x86_64.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n100 (arch/x86/kernel/sys_x86_64.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/sys_x86_64.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n91 (arch/x86/kernel/sys_x86_64.c:91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/sys_x86_64.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n91 (arch/x86/kernel/sys_x86_64.c:91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ae4b064e2a616b545acf02b8f50cc513b32c7522#n294 (arch/x86/entry/common.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7ddd09fc4b745fb1d8942f95389583e08412e0cd (7ddd09fc4b74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf8d1cd4386535004c4afe7f03d37f9864c9940e (bf8d1cd43865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae4b064e2a616b545acf02b8f50cc513b32c7522 (ae4b064e2a61)