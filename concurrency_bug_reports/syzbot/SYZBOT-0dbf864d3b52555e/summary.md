# SYZBOT-0dbf864d3b52555e - Syzbot Bug Report

## Title
KASAN: use-after-free Read in update_blocked_averages

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=0dbf864d3b52555e8265
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bc6e019b6ee65ff4ebf3ca272f774cf6c67db669 (fou: Prevent unbounded recursion in GUE error handler also with UDP-Lite)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=b8a51b38e4d4dec3e379d52c0fe1a66827f7cf1e (fou, fou6: ICMP error handlers for FoU and GUE)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/fair.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n3324 (kernel/sched/fair.c:3324)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/fair.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n7400 (kernel/sched/fair.c:7400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/ipv4/udp.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n682 (net/ipv4/udp.c:682)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/report.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n433 (mm/kasan/report.c:433)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/fair.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n3324 (kernel/sched/fair.c:3324)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/sched/fair.c?id=3e536cff34244959c81575733c9ca60633f74e1b#n7400 (kernel/sched/fair.c:7400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3e536cff34244959c81575733c9ca60633f74e1b (3e536cff3424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=12ceaf8864c269467846379ebea56a2b996f9e3b (12ceaf8864c2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=358be656406dce296fafeac7a913ba33e9a66971 (358be656406d)