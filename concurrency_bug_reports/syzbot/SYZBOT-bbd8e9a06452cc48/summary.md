# SYZBOT-bbd8e9a06452cc48 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in rds_tcp_tune

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bbd8e9a06452cc48059b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ebeeb1ad9b8adcc37c2ec21a96f39e9d35199b46 (rds: tcp: use rds_destroy_pending() to synchronize netns/module teardown and rds connection/workq management)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/rds/tcp.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n397 (net/rds/tcp.c:397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/rds/tcp.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n397 (net/rds/tcp.c:397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/rds/tcp_connect.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n113 (net/rds/tcp_connect.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/rds/threads.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n175 (net/rds/threads.c:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2113 (kernel/workqueue.c:2113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n238 (kernel/kthread.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n541 (arch/x86/entry/entry_64.S:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n552 (mm/kasan/kasan.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n3705 (mm/slab.c:3705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n3714 (mm/slab.c:3714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n517 (include/linux/slab.h:517)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n701 (include/linux/slab.h:701)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n108 (net/core/net_namespace.c:108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n302 (net/core/net_namespace.c:302)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n426 (net/core/net_namespace.c:426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/nsproxy.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n107 (kernel/nsproxy.c:107)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/nsproxy.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n206 (kernel/nsproxy.c:206)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2415 (kernel/fork.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2365 (kernel/fork.c:2365)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n520 (mm/kasan/kasan.c:520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/kasan.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n527 (mm/kasan/kasan.c:527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n3485 (mm/slab.c:3485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n3800 (mm/slab.c:3800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n132 (net/core/net_namespace.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n154 (net/core/net_namespace.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n152 (net/core/net_namespace.c:152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n495 (net/core/net_namespace.c:495)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2113 (kernel/workqueue.c:2113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n2247 (kernel/workqueue.c:2247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n238 (kernel/kthread.c:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=761914dd2975bc443024f0ec10a66a26b7186ec2#n541 (arch/x86/entry/entry_64.S:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=761914dd2975bc443024f0ec10a66a26b7186ec2 (761914dd2975)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=761914dd2975bc443024f0ec10a66a26b7186ec2 (761914dd2975)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=761914dd2975bc443024f0ec10a66a26b7186ec2 (761914dd2975)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=761914dd2975bc443024f0ec10a66a26b7186ec2 (761914dd2975)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a362f6d2cdbd089dd7040ba66dcb0ad276a20cf7 (a362f6d2cdbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a362f6d2cdbd089dd7040ba66dcb0ad276a20cf7 (a362f6d2cdbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a362f6d2cdbd089dd7040ba66dcb0ad276a20cf7 (a362f6d2cdbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a362f6d2cdbd089dd7040ba66dcb0ad276a20cf7 (a362f6d2cdbd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=fdddade65d7b5f8779374eb73d09889185280f60 (fdddade65d7b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=fdddade65d7b5f8779374eb73d09889185280f60 (fdddade65d7b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=fdddade65d7b5f8779374eb73d09889185280f60 (fdddade65d7b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e (8418f8876404)