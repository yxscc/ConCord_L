# SYZBOT-a9dbb3c3e64b6253 - Syzbot Bug Report

## Title
WARNING in perf_trace_buf_alloc (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a9dbb3c3e64b62536a4bc5ee7bbd4ca627566188
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4d220ed0f8140c478ab7b0a14d96821da639b646 (bpf: remove tracepoints from bpf core)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_event_perf.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n274 (kernel/trace/trace_event_perf.c:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_event_perf.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n273 (kernel/trace/trace_event_perf.c:273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/panic.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n181 (kernel/panic.c:181)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/panic.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n542 (kernel/panic.c:542)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/bug.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n184 (lib/bug.c:184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/traps.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n178 (arch/x86/kernel/traps.c:178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/traps.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n212 (arch/x86/kernel/traps.c:212)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/traps.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n261 (arch/x86/kernel/traps.c:261)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/traps.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n298 (arch/x86/kernel/traps.c:298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/traps.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n311 (arch/x86/kernel/traps.c:311)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n906 (arch/x86/entry/entry_64.S:906)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/trace/trace_event_perf.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n273 (kernel/trace/trace_event_perf.c:273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/bpf.h?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n228 (include/trace/events/bpf.h:228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/trace/events/bpf.h?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n274 (include/trace/events/bpf.h:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n597 (kernel/bpf/syscall.c:597)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n1478 (kernel/bpf/syscall.c:1478)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0#n1453 (kernel/bpf/syscall.c:1453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0 (5cb0512c02ec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0 (5cb0512c02ec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d6a2cf07f0c91e339d2c53f1e1ca6e731af2e72a (d6a2cf07f0c9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0 (5cb0512c02ec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5cb0512c02ecd7e6214e912e4c150f4219ac78e0 (5cb0512c02ec)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=0b6b8a3dd86db78c3f38587d667d77065c75e4f8 (0b6b8a3dd86d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=615a9474985799c8b48645b8e95a9b9f0691f56a (615a94749857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=615a9474985799c8b48645b8e95a9b9f0691f56a (615a94749857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=615a9474985799c8b48645b8e95a9b9f0691f56a (615a94749857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=615a9474985799c8b48645b8e95a9b9f0691f56a (615a94749857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=615a9474985799c8b48645b8e95a9b9f0691f56a (615a94749857)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=7928b2cbe55b2a410a0f5c1f154610059c57b1b2 (7928b2cbe55b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=617aebe6a97efa539cc4b8a52adccd89596e6be0 (617aebe6a97e)