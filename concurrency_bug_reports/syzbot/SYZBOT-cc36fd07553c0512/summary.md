# SYZBOT-cc36fd07553c0512 - Syzbot Bug Report

## Title
BUG: unable to handle kernel paging request in bpf_trace_run2

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 8
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=cc36fd07553c0512f5f7
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=befe6d946551d65cddbd32b9cb0170b0249fd5ed (tracepoint: Do not fail unregistering a probe due to memory failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=58956317c8de52009d1a38a721474c24aef74fe7 (neighbor: Improve garbage collection)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=befe6d946551d65cddbd32b9cb0170b0249fd5ed (tracepoint: Do not fail unregistering a probe due to memory failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=1245008122d7311683d70c05b2eea167a314fb5f (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=1245008122d7311683d70c05b2eea167a314fb5f (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=1245008122d7311683d70c05b2eea167a314fb5f (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/commit/?id=1245008122d7311683d70c05b2eea167a314fb5f (bpf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/bpf.h?id=1245008122d7311683d70c05b2eea167a314fb5f#n586 (include/linux/bpf.h:586)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n1887 (kernel/trace/bpf_trace.c:1887)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n1924 (kernel/trace/bpf_trace.c:1924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/trace/events/syscalls.h?id=1245008122d7311683d70c05b2eea167a314fb5f#n18 (include/trace/events/syscalls.h:18)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/entry/common.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n64 (kernel/entry/common.c:64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/entry/common.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n82 (kernel/entry/common.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/arch/x86/entry/common.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n41 (arch/x86/entry/common.c:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/include/linux/bpf.h?id=1245008122d7311683d70c05b2eea167a314fb5f#n586 (include/linux/bpf.h:586)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n1887 (kernel/trace/bpf_trace.c:1887)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/tree/kernel/trace/bpf_trace.c?id=1245008122d7311683d70c05b2eea167a314fb5f#n1924 (kernel/trace/bpf_trace.c:1924)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=1245008122d7311683d70c05b2eea167a314fb5f (1245008122d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=04901aab40ea3779f6fc6383ef74d8e130e817bf (04901aab40ea)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=4e0396c59559264442963b349ab71f66e471f84d (4e0396c59559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=c66dca98a24cb5f3493dd08d40bcfa94a220fa92 (c66dca98a24c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=435ccfa894e35e3d4a1799e6ac030e48a7b69ef5 (435ccfa894e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=d82a532a611572d85fd2610ec41b5c9e222931b6 (d82a532a6115)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git/log/?id=1245008122d7311683d70c05b2eea167a314fb5f (1245008122d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=482ec343f40a8822ed2e1c21fba2ad678ef36754 (482ec343f40a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=6208689fb3e623d3576dd61866cb99b40f75dc53 (6208689fb3e6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=70b971118e074d5042715587953f27929e99117a (70b971118e07)