# SYZBOT-cadfb89c2ee55956 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in fib_compute_spec_dst

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cadfb89c2ee559569a8022ef777e5ea67de10d9a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c543cb4a5f07e09237ec0fc2c60c9f131b2c79ad (ipv4: ensure rcu_read_lock() in ipv4_link_failure())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/inetdevice.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n220 (include/linux/inetdevice.h:220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/lockdep.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n170 (include/linux/lockdep.h:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1315 (kernel/time/timer.c:1315)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/lib/dump_stack.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/locking/lockdep.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n5162 (kernel/locking/lockdep.c:5162)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/linux/inetdevice.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n220 (include/linux/inetdevice.h:220)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/fib_frontend.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n294 (net/ipv4/fib_frontend.c:294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/ip_options.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n245 (net/ipv4/ip_options.c:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/ip_options.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n343 (net/ipv4/ip_options.c:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/route.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1195 (net/ipv4/route.c:1195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/include/net/dst.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n427 (include/net/dst.h:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/ipv4/arp.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n297 (net/ipv4/arp.c:297)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/neighbour.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n995 (net/core/neighbour.c:995)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/net/core/neighbour.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1081 (net/core/neighbour.c:1081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1325 (kernel/time/timer.c:1325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1362 (kernel/time/timer.c:1362)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1681 (kernel/time/timer.c:1681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1649 (kernel/time/timer.c:1649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/time/timer.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1694 (kernel/time/timer.c:1694)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/softirq.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n293 (kernel/softirq.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/softirq.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n374 (kernel/softirq.c:374)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/softirq.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n414 (kernel/softirq.c:414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/include/asm/apic.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n536 (arch/x86/include/asm/apic.h:536)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/kernel/apic/apic.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n1062 (arch/x86/kernel/apic/apic.c:1062)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/entry/entry_64.S?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n807 (arch/x86/entry/entry_64.S:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/include/asm/irqflags.h?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n58 (arch/x86/include/asm/irqflags.h:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/kernel/process.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n567 (arch/x86/kernel/process.c:567)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/sched/idle.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n93 (kernel/sched/idle.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/sched/idle.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n153 (kernel/sched/idle.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/sched/idle.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n262 (kernel/sched/idle.c:262)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/kernel/sched/idle.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n353 (kernel/sched/idle.c:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/init/main.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n450 (init/main.c:450)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/init/main.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n747 (init/main.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/kernel/head64.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n470 (arch/x86/kernel/head64.c:470)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/kernel/head64.c?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n451 (arch/x86/kernel/head64.c:451)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/tree/arch/x86/kernel/head_64.S?id=ed0de45a1008991fdaa27a0152befcb74d126a8b#n243 (arch/x86/kernel/head_64.S:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=ed0de45a1008991fdaa27a0152befcb74d126a8b (ed0de45a1008)