# SYZBOT-a3e82ae343b26b4d - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in vma_alloc_folio_noprof

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a3e82ae343b26b4d2335
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=280e36f0d5b997173d014c07484c03a7f7750668 (nsfs: use cleanup guard)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ca567df74a28a9fb368c6b2d93e864113f73f5c2 (nsfs: add pid translation ioctls)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/sched/mm.h?id=3fe121b622825ff8cc995a1e6b026181c48188db#n337 (include/linux/sched/mm.h:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n94 (lib/dump_stack.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n8526 (kernel/sched/core.c:8526)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/sched/mm.h?id=3fe121b622825ff8cc995a1e6b026181c48188db#n337 (include/linux/sched/mm.h:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/page_alloc.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n4503 (mm/page_alloc.c:4503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/page_alloc.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n4721 (mm/page_alloc.c:4721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n2263 (mm/mempolicy.c:2263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n2281 (mm/mempolicy.c:2281)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/mempolicy.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n2312 (mm/mempolicy.c:2312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n3342 (mm/memory.c:3342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n3734 (mm/memory.c:3734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n5545 (mm/memory.c:5545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n5672 (mm/memory.c:5672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/mm/memory.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n5837 (mm/memory.c:5837)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n1338 (arch/x86/mm/fault.c:1338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n1481 (arch/x86/mm/fault.c:1481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/mm/fault.c?id=3fe121b622825ff8cc995a1e6b026181c48188db#n1539 (arch/x86/mm/fault.c:1539)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/idtentry.h?id=3fe121b622825ff8cc995a1e6b026181c48188db#n623 (arch/x86/include/asm/idtentry.h:623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=3fe121b622825ff8cc995a1e6b026181c48188db (3fe121b62282)