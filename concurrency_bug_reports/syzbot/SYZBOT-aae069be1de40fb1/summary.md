# SYZBOT-aae069be1de40fb1 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in copy_huge_page

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=aae069be1de40fb11825
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a4aeaa06d45e90f9b279f0b09de84bd00006e733 (mm: khugepaged: skip huge page collapse for special files)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n758 (mm/util.c:758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mmap_lock.h?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n71 (include/linux/mmap_lock.h:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1314 (mm/mempolicy.c:1314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n363 (include/linux/spinlock.h:363)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n723 (mm/migrate.c:723)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n9538 (kernel/sched/core.c:9538)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n758 (mm/util.c:758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n619 (mm/migrate.c:619)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n758 (mm/migrate.c:758)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n905 (mm/migrate.c:905)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1070 (mm/migrate.c:1070)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1211 (mm/migrate.c:1211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1488 (mm/migrate.c:1488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1340 (mm/mempolicy.c:1340)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1483 (mm/mempolicy.c:1483)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1490 (mm/mempolicy.c:1490)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1486 (mm/mempolicy.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n1486 (mm/mempolicy.c:1486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1da38549dd64c7f5dd22427f12dfa8db3d8a722b (1da38549dd64)