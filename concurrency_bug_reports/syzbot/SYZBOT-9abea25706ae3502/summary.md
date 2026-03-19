# SYZBOT-9abea25706ae3502 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in sock_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9abea25706ae35022385a41f61e579ed66e88a3f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a5739435b5a3b8c449f8844ecd71a3b1e89f0a33 (fix kcm_clone())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n601 (net/socket.c:601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n430 (mm/kasan/report.c:430)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n601 (net/socket.c:601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n1125 (net/socket.c:1125)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n210 (fs/file_table.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n244 (fs/file_table.c:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/task_work.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/task_work.h?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n22 (include/linux/task_work.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n865 (kernel/exit.c:865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n968 (kernel/exit.c:968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/signal.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n2335 (kernel/signal.c:2335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/kernel/signal.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n809 (arch/x86/kernel/signal.c:809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n158 (arch/x86/entry/common.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n195 (arch/x86/entry/common.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n264 (arch/x86/entry/common.c:264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n551 (mm/kasan/kasan.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n3613 (mm/slab.c:3613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/slab.h?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n499 (include/linux/slab.h:499)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n253 (net/socket.c:253)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/inode.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n208 (fs/inode.c:208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/inode.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n890 (fs/inode.c:890)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n565 (net/socket.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n1225 (net/socket.c:1225)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n1301 (net/socket.c:1301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n1331 (net/socket.c:1331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n1311 (net/socket.c:1311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/kasan.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n524 (mm/kasan/kasan.c:524)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n3491 (mm/slab.c:3491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n3806 (mm/slab.c:3806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/rcu.h?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n190 (kernel/rcu/rcu.h:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n2758 (kernel/rcu/tree.c:2758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n3012 (kernel/rcu/tree.c:3012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n2979 (kernel/rcu/tree.c:2979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/rcu/tree.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n2996 (kernel/rcu/tree.c:2996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/softirq.c?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c#n285 (kernel/softirq.c:285)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1d3b78bbc6e983fabb3fbf91b76339bf66e4a12c (1d3b78bbc6e9)