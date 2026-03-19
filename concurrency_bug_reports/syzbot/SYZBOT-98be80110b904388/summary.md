# SYZBOT-98be80110b904388 - Syzbot Bug Report

## Title
kernel panic: System is deadlocked on memory

- **Crash Type**: kernel panic
- **Subsystem**: 
- **Reproducer**: 2
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=98be80110b9043885626
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9066e5cfb73cdbcdbb49e87999482ab615e9fc76 (mm, oom: make the calculation of oom badness more accurate)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=e642d9be463d02c735cd99a9a904063324ee03d6 (mm, oom: make the calculation of oom badness more accurate)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/panic.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n231 (kernel/panic.c:231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/oom_kill.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1106 (mm/oom_kill.c:1106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/oom_kill.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1041 (mm/oom_kill.c:1041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/oom_kill.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1135 (mm/oom_kill.c:1135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n930 (arch/x86/mm/fault.c:930)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1317 (arch/x86/mm/fault.c:1317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1351 (arch/x86/mm/fault.c:1351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n1404 (arch/x86/mm/fault.c:1404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/idtentry.h?id=d31958b30ea3b7b6e522d6bf449427748ad45822#n544 (arch/x86/include/asm/idtentry.h:544)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=d31958b30ea3b7b6e522d6bf449427748ad45822 (d31958b30ea3)