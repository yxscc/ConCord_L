# SYZBOT-5122337eb075dfd1 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context at net/core/dev.c:LINE

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: syz
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5122337eb075dfd1db59b0fb53d17df3ca0cf813
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cee271678d0e3177a25d0fcb2fa5e051d48e4262 (xsk: do not call synchronize_net() under RCU read lock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=0238df646e6224016a45505d2c111a24669ebe21#n9010 (net/core/dev.c:9010)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n806 (kernel/bpf/syscall.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0238df646e6224016a45505d2c111a24669ebe21#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=0238df646e6224016a45505d2c111a24669ebe21#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=0238df646e6224016a45505d2c111a24669ebe21#n6143 (kernel/sched/core.c:6143)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=0238df646e6224016a45505d2c111a24669ebe21#n6096 (kernel/sched/core.c:6096)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/core/dev.c?id=0238df646e6224016a45505d2c111a24669ebe21#n9010 (net/core/dev.c:9010)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/xskmap.c?id=0238df646e6224016a45505d2c111a24669ebe21#n197 (kernel/bpf/xskmap.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n829 (kernel/bpf/syscall.c:829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n2363 (kernel/bpf/syscall.c:2363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n2334 (kernel/bpf/syscall.c:2334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n2334 (kernel/bpf/syscall.c:2334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=0238df646e6224016a45505d2c111a24669ebe21#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=0238df646e6224016a45505d2c111a24669ebe21#n806 (kernel/bpf/syscall.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0238df646e6224016a45505d2c111a24669ebe21 (0238df646e62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0238df646e6224016a45505d2c111a24669ebe21 (0238df646e62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0238df646e6224016a45505d2c111a24669ebe21 (0238df646e62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=7e823644b60555f70f241274b8d0120dd919269a (7e823644b605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=abf1a08ff3237a27188ff8cc2904f2cea893af55 (abf1a08ff323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=ae16eea39a86735f4ed0b5a6e9fe43c6cedb13b3 (ae16eea39a86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=7e823644b60555f70f241274b8d0120dd919269a (7e823644b605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=aadd4355918fe6e9044a9042fa5968e0a0901681 (aadd4355918f)