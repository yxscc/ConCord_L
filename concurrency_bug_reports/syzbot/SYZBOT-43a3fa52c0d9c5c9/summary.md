# SYZBOT-43a3fa52c0d9c5c9 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in brnf_exit_net

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=43a3fa52c0d9c5c94f41
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7e6daf50e1f4ea0ecd56406beb64ffc66e1e94db (netfilter: bridge: prevent UAF in brnf_exit_net())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=b38d37a08ec4b19a9b9ec3a1ff5566781fcae1f1 (Merge remote-tracking branch 'drm/drm-next')
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1121 (net/bridge/br_netfilter_hooks.c:1121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1141 (net/bridge/br_netfilter_hooks.c:1141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n482 (mm/kasan/report.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n614 (mm/kasan/common.c:614)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/generic_report.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n132 (mm/kasan/generic_report.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1121 (net/bridge/br_netfilter_hooks.c:1121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1141 (net/bridge/br_netfilter_hooks.c:1141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n154 (net/core/net_namespace.c:154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n553 (net/core/net_namespace.c:553)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2269 (kernel/workqueue.c:2269)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2415 (kernel/workqueue.c:2415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n255 (kernel/kthread.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n71 (mm/kasan/common.c:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n79 (mm/kasan/common.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n489 (mm/kasan/common.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n462 (mm/kasan/common.c:462)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n503 (mm/kasan/common.c:503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n3645 (mm/slab.c:3645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n3654 (mm/slab.c:3654)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n552 (include/linux/slab.h:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/slab.h?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n743 (include/linux/slab.h:743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/proc/proc_sysctl.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1327 (fs/proc/proc_sysctl.c:1327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/sysctl_net.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n121 (net/sysctl_net.c:121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1105 (net/bridge/br_netfilter_hooks.c:1105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/bridge/br_netfilter_hooks.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n1126 (net/bridge/br_netfilter_hooks.c:1126)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n130 (net/core/net_namespace.c:130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n316 (net/core/net_namespace.c:316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n439 (net/core/net_namespace.c:439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/nsproxy.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n103 (kernel/nsproxy.c:103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/nsproxy.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n202 (kernel/nsproxy.c:202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2822 (kernel/fork.c:2822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2890 (kernel/fork.c:2890)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2888 (kernel/fork.c:2888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2888 (kernel/fork.c:2888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n301 (arch/x86/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n71 (mm/kasan/common.c:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n79 (mm/kasan/common.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n451 (mm/kasan/common.c:451)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/common.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n459 (mm/kasan/common.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n3417 (mm/slab.c:3417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/slab.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n3746 (mm/slab.c:3746)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/rcu.h?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n215 (kernel/rcu/rcu.h:215)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2092 (kernel/rcu/tree.c:2092)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2310 (kernel/rcu/tree.c:2310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/rcu/tree.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n2291 (kernel/rcu/tree.c:2291)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/softirq.c?id=1c6b40509daf5190b1fd2c758649f7df1da4827b#n292 (kernel/softirq.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1c6b40509daf5190b1fd2c758649f7df1da4827b (1c6b40509daf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=dc636f5d78de487ec493a9cc455c9eb595749470 (dc636f5d78de)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=dc636f5d78de487ec493a9cc455c9eb595749470 (dc636f5d78de)