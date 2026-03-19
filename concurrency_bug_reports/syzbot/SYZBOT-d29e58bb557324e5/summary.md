# SYZBOT-d29e58bb557324e5 - Syzbot Bug Report

## Title
KASAN: vmalloc-out-of-bounds Read in bpf_trace_run3

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 17
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d29e58bb557324e55e5e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=befe6d946551d65cddbd32b9cb0170b0249fd5ed (tracepoint: Do not fail unregistering a probe due to memory failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=9df1c28bb75217b244257152ab7d788bb2a386d0 (bpf: add writable context for raw tracepoints)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=080b6f40763565f65ebb9540219c71ce885cf568 (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=080b6f40763565f65ebb9540219c71ce885cf568 (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n2045 (kernel/trace/bpf_trace.c:2045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n2083 (kernel/trace/bpf_trace.c:2083)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/lib/dump_stack.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/lib/dump_stack.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/mm/kasan/report.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n385 (mm/kasan/report.c:385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/mm/kasan/report.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n545 (mm/kasan/report.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/mm/kasan/report.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n562 (mm/kasan/report.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n2045 (kernel/trace/bpf_trace.c:2045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n2083 (kernel/trace/bpf_trace.c:2083)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/trace/events/sched.h?id=080b6f40763565f65ebb9540219c71ce885cf568#n138 (include/trace/events/sched.h:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/trace/events/sched.h?id=080b6f40763565f65ebb9540219c71ce885cf568#n138 (include/trace/events/sched.h:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/trace/events/sched.h?id=080b6f40763565f65ebb9540219c71ce885cf568#n138 (include/trace/events/sched.h:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/sched/core.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n4520 (kernel/sched/core.c:4520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/sched/core.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n4601 (kernel/sched/core.c:4601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/workqueue.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n2439 (kernel/workqueue.c:2439)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/kthread.c?id=080b6f40763565f65ebb9540219c71ce885cf568#n292 (kernel/kthread.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/arch/x86/entry/entry_64.S?id=080b6f40763565f65ebb9540219c71ce885cf568#n296 (arch/x86/entry/entry_64.S:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=080b6f40763565f65ebb9540219c71ce885cf568 (080b6f407635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f8ad8187c3b536ee2b10502a8340c014204a1af0 (f8ad8187c3b5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=b2e37a7114ef52b862b4421ed4cd40c4ed2a0642 (b2e37a7114ef)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=ee5cc0363ea0d587f62349ff3b3e2dfa751832e4 (ee5cc0363ea0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=080b6f40763565f65ebb9540219c71ce885cf568 (080b6f407635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=c36538798fc6c80bd8bdaddad803b0c86dc13d7c (c36538798fc6)