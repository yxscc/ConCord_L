# SYZBOT-79fcba037b6df737 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in mas_walk (3)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=79fcba037b6df73756d3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=edd33b8807a1fa6268a71758bf38de0b4adf2e70 (mempolicy: migration attempt to match interleave nodes)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n856 (lib/maple_tree.c:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n6711 (kernel/locking/lockdep.c:6711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n856 (lib/maple_tree.c:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n854 (lib/maple_tree.c:854)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n1385 (lib/maple_tree.c:1385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n3705 (lib/maple_tree.c:3705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n4888 (lib/maple_tree.c:4888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n5948 (lib/maple_tree.c:5948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n5989 (lib/maple_tree.c:5989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/mm.h?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n952 (include/linux/mm.h:952)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n1328 (mm/mempolicy.c:1328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n1486 (mm/mempolicy.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n51 (arch/x86/entry/common.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n82 (arch/x86/entry/common.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n812 (lib/maple_tree.c:812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/lockdep.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n6711 (kernel/locking/lockdep.c:6711)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n812 (lib/maple_tree.c:812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n809 (lib/maple_tree.c:809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n2827 (lib/maple_tree.c:2827)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n3712 (lib/maple_tree.c:3712)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n4888 (lib/maple_tree.c:4888)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n5948 (lib/maple_tree.c:5948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/maple_tree.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n5989 (lib/maple_tree.c:5989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/mm.h?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n952 (include/linux/mm.h:952)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n1328 (mm/mempolicy.c:1328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n1486 (mm/mempolicy.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n51 (arch/x86/entry/common.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d#n82 (arch/x86/entry/common.c:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f017d9a92a735ac1adc8875955621eda6ae1b3e6 (f017d9a92a73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f017d9a92a735ac1adc8875955621eda6ae1b3e6 (f017d9a92a73)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=e8361b005d7c92997d12f2b85a9e4a525738bd9d (e8361b005d7c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=7d730f1bf6f39ece2d9f3ae682f12e5b593d534d (7d730f1bf6f3)