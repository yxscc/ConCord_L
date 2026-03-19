# SYZBOT-845923d217294752 - Syzbot Bug Report

## Title
KASAN: vmalloc-out-of-bounds Read in bpf_trace_run2

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 17
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=845923d2172947529b58
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=befe6d946551d65cddbd32b9cb0170b0249fd5ed (tracepoint: Do not fail unregistering a probe due to memory failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=0a93dc1c18fd86f936bcb44f72dc044c0ea826a8 ([media] dvb-core: don't break long lines)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=befe6d946551d65cddbd32b9cb0170b0249fd5ed (tracepoint: Do not fail unregistering a probe due to memory failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=70b971118e074d5042715587953f27929e99117a (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=70b971118e074d5042715587953f27929e99117a (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=70b971118e074d5042715587953f27929e99117a (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=70b971118e074d5042715587953f27929e99117a (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/trace/bpf_trace.c?id=70b971118e074d5042715587953f27929e99117a#n1937 (kernel/trace/bpf_trace.c:1937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/trace/bpf_trace.c?id=70b971118e074d5042715587953f27929e99117a#n1974 (kernel/trace/bpf_trace.c:1974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=70b971118e074d5042715587953f27929e99117a#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/lib/dump_stack.c?id=70b971118e074d5042715587953f27929e99117a#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=70b971118e074d5042715587953f27929e99117a#n383 (mm/kasan/report.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=70b971118e074d5042715587953f27929e99117a#n513 (mm/kasan/report.c:513)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/mm/kasan/report.c?id=70b971118e074d5042715587953f27929e99117a#n530 (mm/kasan/report.c:530)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/trace/bpf_trace.c?id=70b971118e074d5042715587953f27929e99117a#n1937 (kernel/trace/bpf_trace.c:1937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/trace/bpf_trace.c?id=70b971118e074d5042715587953f27929e99117a#n1974 (kernel/trace/bpf_trace.c:1974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/include/trace/events/syscalls.h?id=70b971118e074d5042715587953f27929e99117a#n18 (include/trace/events/syscalls.h:18)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/entry/common.c?id=70b971118e074d5042715587953f27929e99117a#n64 (kernel/entry/common.c:64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/kernel/entry/common.c?id=70b971118e074d5042715587953f27929e99117a#n82 (kernel/entry/common.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/arch/x86/entry/common.c?id=70b971118e074d5042715587953f27929e99117a#n41 (arch/x86/entry/common.c:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=70b971118e074d5042715587953f27929e99117a (70b971118e07)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=557c223b643a35effec9654958d8edc62fd2603a (557c223b643a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ba4f184e126b751d1bffad5897f263108befc780 (ba4f184e126b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=4e0396c59559264442963b349ab71f66e471f84d (4e0396c59559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=482ec343f40a8822ed2e1c21fba2ad678ef36754 (482ec343f40a)