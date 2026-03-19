# SYZBOT-5b22981f6d3c7be1 - Syzbot Bug Report

## Title
KCSAN: data-race in br_handle_frame_finish / br_handle_frame_finish (8)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5b22981f6d3c7be18c6e633606bcf51821e93eff
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=44bdb313da57322c9b3c108eb66981c6ec6509f4 (net: bridge: use DEV_STATS_INC())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n189 (net/bridge/br_input.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n304 (include/linux/netfilter.h:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_netfilter_ipv6.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n178 (net/bridge/br_netfilter_ipv6.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_netfilter_hooks.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n508 (net/bridge/br_netfilter_hooks.c:508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n144 (include/linux/netfilter.h:144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n272 (net/bridge/br_input.c:272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n417 (net/bridge/br_input.c:417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5417 (net/core/dev.c:5417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5521 (net/core/dev.c:5521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5637 (net/core/dev.c:5637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5965 (net/core/dev.c:5965)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6527 (net/core/dev.c:6527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6594 (net/core/dev.c:6594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6727 (net/core/dev.c:6727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n553 (kernel/softirq.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n921 (kernel/softirq.c:921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/smpboot.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n164 (kernel/smpboot.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n189 (net/bridge/br_input.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n304 (include/linux/netfilter.h:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_netfilter_ipv6.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n178 (net/bridge/br_netfilter_ipv6.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_netfilter_hooks.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n508 (net/bridge/br_netfilter_hooks.c:508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/netfilter.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n144 (include/linux/netfilter.h:144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n272 (net/bridge/br_input.c:272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/bridge/br_input.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n417 (net/bridge/br_input.c:417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5417 (net/core/dev.c:5417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5521 (net/core/dev.c:5521)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5637 (net/core/dev.c:5637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n5965 (net/core/dev.c:5965)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6527 (net/core/dev.c:6527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6594 (net/core/dev.c:6594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n6727 (net/core/dev.c:6727)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n553 (kernel/softirq.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n454 (kernel/softirq.c:454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n381 (kernel/softirq.c:381)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n167 (include/linux/spinlock_api_smp.h:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n210 (kernel/locking/spinlock.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n396 (include/linux/spinlock.h:396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/translation-table.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n1356 (net/batman-adv/translation-table.c:1356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/batman-adv/translation-table.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n3560 (net/batman-adv/translation-table.c:3560)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n2630 (kernel/workqueue.c:2630)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n2703 (kernel/workqueue.c:2703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n2784 (kernel/workqueue.c:2784)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n388 (kernel/kthread.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788#n304 (arch/x86/entry/entry_64.S:304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ad8a69f361b9b9a0272ed66f04e6060b736d2788 (ad8a69f361b9)