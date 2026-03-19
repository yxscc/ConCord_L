# SYZBOT-419c4b42acc36c42 - Syzbot Bug Report

## Title
KCSAN: data-race in try_to_migrate_one / zap_page_range_single

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=419c4b42acc36c420ad3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2e976567233228ff928c2405f7e03ebb7fb7aa50 (mm: annotate data race in update_hiwater_rss)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2669 (include/linux/mm.h:2669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2012 (mm/memory.c:2012)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n3834 (mm/memory.c:3834)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n3851 (mm/memory.c:3851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n3917 (mm/memory.c:3917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n3954 (mm/memory.c:3954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n3672 (mm/shmem.c:3672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n338 (fs/open.c:338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1025 (mm/madvise.c:1025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1260 (mm/madvise.c:1260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1502 (mm/madvise.c:1502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1689 (mm/madvise.c:1689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1705 (mm/madvise.c:1705)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1703 (mm/madvise.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1703 (mm/madvise.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n29 (arch/x86/include/generated/asm/syscalls_64.h:29)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2668 (include/linux/mm.h:2668)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2183 (mm/rmap.c:2183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2708 (mm/rmap.c:2708)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1320 (mm/migrate.c:1320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1866 (mm/migrate.c:1866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1989 (mm/migrate.c:1989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n2098 (mm/migrate.c:2098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1394 (mm/mempolicy.c:1394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1537 (mm/mempolicy.c:1537)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1611 (mm/mempolicy.c:1611)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1607 (mm/mempolicy.c:1607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n1607 (mm/mempolicy.c:1607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n238 (arch/x86/include/generated/asm/syscalls_64.h:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=2408a807bfc3f738850ef5ad5e3fd59d66168996#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2408a807bfc3f738850ef5ad5e3fd59d66168996 (2408a807bfc3)