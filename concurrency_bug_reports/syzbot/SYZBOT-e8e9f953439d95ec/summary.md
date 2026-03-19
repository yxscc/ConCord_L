# SYZBOT-e8e9f953439d95ec - Syzbot Bug Report

## Title
KASAN: use-after-free Read in get_mm_exe_file

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e8e9f953439d95ec3eb8012da8676fb0e28d8764
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2b7e8665b4ff51c034c55df3cff76518d1a9ee3a (fork: fix incorrect fput of ->exe_file causing use-after-free)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/compiler.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n276 (include/linux/compiler.h:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic64_64.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n21 (arch/x86/include/asm/atomic64_64.h:21)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic64_64.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n201 (arch/x86/include/asm/atomic64_64.h:201)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n989 (kernel/fork.c:989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n252 (mm/kasan/report.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n351 (mm/kasan/report.c:351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/kasan/report.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n409 (mm/kasan/report.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n103 (arch/x86/include/asm/atomic.h:103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n671 (kernel/fork.c:671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1178 (kernel/fork.c:1178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1232 (kernel/fork.c:1232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n103 (arch/x86/include/asm/atomic.h:103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n671 (kernel/fork.c:671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1178 (kernel/fork.c:1178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1232 (kernel/fork.c:1232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1734 (kernel/fork.c:1734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1547 (kernel/fork.c:1547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n2026 (kernel/fork.c:2026)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n2136 (kernel/fork.c:2136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n2130 (kernel/fork.c:2130)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic.h?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n103 (arch/x86/include/asm/atomic.h:103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n671 (kernel/fork.c:671)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1178 (kernel/fork.c:1178)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/fork.c?id=bb70832dd42b298d4303fd054bf18a78650ff04a#n1232 (kernel/fork.c:1232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=bb70832dd42b298d4303fd054bf18a78650ff04a (bb70832dd42b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=5d51332f20b270812376cf8751987e283f30de4a (5d51332f20b2)