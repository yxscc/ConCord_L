# SYZBOT-f36cfe60b1006a94 - Syzbot Bug Report

## Title
KCSAN: data-race in page_counter_try_charge / page_counter_try_charge (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f36cfe60b1006a94f9dc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6e4bd50f3888fa8fea8bc66a0ad4ad5f1c862961 (mm/page_counter: fix various data races at memsw)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_counter.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n134 (mm/page_counter.c:134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memcontrol.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n2644 (mm/memcontrol.c:2644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memcontrol.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n6704 (mm/memcontrol.c:6704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/huge_memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n596 (mm/huge_memory.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/huge_memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n775 (mm/huge_memory.c:775)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4110 (mm/memory.c:4110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4331 (mm/memory.c:4331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4397 (mm/memory.c:4397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1294 (arch/x86/mm/fault.c:1294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1364 (arch/x86/mm/fault.c:1364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1417 (arch/x86/mm/fault.c:1417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n538 (arch/x86/include/asm/idtentry.h:538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_counter.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n133 (mm/page_counter.c:133)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memcontrol.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n2644 (mm/memcontrol.c:2644)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memcontrol.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n6704 (mm/memcontrol.c:6704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/huge_memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n596 (mm/huge_memory.c:596)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/huge_memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n775 (mm/huge_memory.c:775)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4110 (mm/memory.c:4110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4331 (mm/memory.c:4331)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n4397 (mm/memory.c:4397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1294 (arch/x86/mm/fault.c:1294)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1364 (arch/x86/mm/fault.c:1364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/mm/fault.c?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n1417 (arch/x86/mm/fault.c:1417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea#n538 (arch/x86/include/asm/idtentry.h:538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fb893de323e2d39f7a1f6df425703a2edbdf56ea (fb893de323e2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=449dc8c97089a6e09fb2dac4d92b1b7ac0eb7c1e (449dc8c97089)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4fa640dc52302b5e62b01b05c755b055549633ae (4fa640dc5230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aa27b32b76d0b1b242d43977da0e5358da1c825f (aa27b32b76d0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cd77006e01b3198c75fb7819b3d0ff89709539bb (cd77006e01b3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=edb543cfe5db6148935a383aeef4d0bfd240216c (edb543cfe5db)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1590a2e1c681b0991bd42c992cabfd380e0338f2 (1590a2e1c681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4a21185cda0fbb860580eeeb4f1a70a9cda332a4 (4a21185cda0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4a21185cda0fbb860580eeeb4f1a70a9cda332a4 (4a21185cda0f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd0d718152e4c65b173070d48ea9dfc06894c3e5 (dd0d718152e4)