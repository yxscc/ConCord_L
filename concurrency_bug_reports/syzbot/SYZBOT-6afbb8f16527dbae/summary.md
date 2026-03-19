# SYZBOT-6afbb8f16527dbae - Syzbot Bug Report

## Title
KCSAN: data-race in dropmon_net_event / trace_napi_poll_hit

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6afbb8f16527dbae6ce409856e10ed54e5b6af6e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dcd54265c8bc14bd023815e36e2d5f9d66ee1fee (drop_monitor: fix data-race in dropmon_net_event / trace_napi_poll_hit)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/drop_monitor.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1579 (net/core/drop_monitor.c:1579)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n84 (kernel/notifier.c:84)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/notifier.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n392 (kernel/notifier.c:392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1919 (net/core/dev.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1931 (net/core/dev.c:1931)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1945 (net/core/dev.c:1945)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n10415 (net/core/dev.c:10415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_tunnel.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n1123 (net/ipv4/ip_tunnel.c:1123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/ip_vti.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n515 (net/ipv4/ip_vti.c:515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n173 (net/core/net_namespace.c:173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/net_namespace.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n597 (net/core/net_namespace.c:597)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n2454 (kernel/workqueue.c:2454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n377 (kernel/kthread.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/drop_monitor.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n292 (net/core/drop_monitor.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/napi.h?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n14 (include/trace/events/napi.h:14)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n6366 (net/core/dev.c:6366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n6432 (net/core/dev.c:6432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n6519 (net/core/dev.c:6519)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n558 (kernel/softirq.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n459 (kernel/softirq.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n383 (kernel/softirq.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock_api_smp.h?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n167 (include/linux/spinlock_api_smp.h:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/spinlock.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n210 (kernel/locking/spinlock.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n394 (include/linux/spinlock.h:394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/ptr_ring.h?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n367 (include/linux/ptr_ring.h:367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireguard/receive.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n506 (drivers/net/wireguard/receive.c:506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n2454 (kernel/workqueue.c:2454)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0#n377 (kernel/kthread.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd81e1c7d5fb126e5fbc5c9e334d7b3ec29a16a0 (dd81e1c7d5fb)