# SYZBOT-f17ba6f9b8d9cc04 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in psi_task_change

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f17ba6f9b8d9cc0498d0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=95fa145479fbc0a0c1fd3274ceb42ec03c042a4a (bpf: sockmap/tls, close can race with map free)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e9db4ef6bf4ca9894bb324c76e01b8f1a16b2650 (bpf: sockhash fix omitted bucket lock in sock_close)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n228 (include/linux/seqlock.h:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n376 (include/linux/seqlock.h:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n382 (include/linux/seqlock.h:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/psi.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n689 (kernel/sched/psi.c:689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/psi.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n780 (kernel/sched/psi.c:780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n482 (mm/kasan/report.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/common.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n612 (mm/kasan/common.c:612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n131 (mm/kasan/generic_report.c:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n228 (include/linux/seqlock.h:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n376 (include/linux/seqlock.h:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/seqlock.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n382 (include/linux/seqlock.h:382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/psi.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n689 (kernel/sched/psi.c:689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/psi.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n780 (kernel/sched/psi.c:780)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/stats.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n100 (kernel/sched/stats.h:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1191 (kernel/sched/core.c:1191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1215 (kernel/sched/core.c:1215)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n3844 (kernel/sched/core.c:3844)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n3944 (kernel/sched/core.c:3944)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/freezer.h?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n172 (include/linux/freezer.h:172)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1679 (kernel/time/hrtimer.c:1679)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1733 (kernel/time/hrtimer.c:1733)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1767 (kernel/time/hrtimer.c:1767)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1754 (kernel/time/hrtimer.c:1754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n1754 (kernel/time/hrtimer.c:1754)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bed38c3e2dca01b358a62b5e73b46e875742fd75#n296 (arch/x86/entry/common.c:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bed38c3e2dca01b358a62b5e73b46e875742fd75 (bed38c3e2dca)