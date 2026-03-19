# SYZBOT-2e3ee45ea14cd0b8 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in munlock_vma_pages_range

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2e3ee45ea14cd0b81f26
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=023e1a8dd502405ba378a7fbb1ce62beb0616708 (mm/rmap: fix new bug: premature return from page_mlock_one())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n482 (mm/mlock.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n105 (lib/dump_stack.c:105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n9154 (kernel/sched/core.c:9154)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n482 (mm/mlock.c:482)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n552 (mm/mlock.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n768 (mm/mlock.c:768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mlock.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n810 (mm/mlock.c:810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=98f7fdced2e0efb1599a37b3e57671a7884f3a25 (98f7fdced2e0)