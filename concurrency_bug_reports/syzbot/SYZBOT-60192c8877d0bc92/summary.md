# SYZBOT-60192c8877d0bc92 - Syzbot Bug Report

## Title
KCSAN: data-race in try_to_migrate_one / zap_page_range_single_batched

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=60192c8877d0bc92a92b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=989c2f55ca4839121cbf23b5802f8513dbd54e1e (mm: silence data-race in update_hiwater_rss)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2657 (include/linux/mm.h:2657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2455 (mm/rmap.c:2455)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2905 (mm/rmap.c:2905)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1324 (mm/migrate.c:1324)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1873 (mm/migrate.c:1873)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1996 (mm/migrate.c:1996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2105 (mm/migrate.c:2105)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1539 (mm/mempolicy.c:1539)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1682 (mm/mempolicy.c:1682)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1756 (mm/mempolicy.c:1756)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1752 (mm/mempolicy.c:1752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1752 (mm/mempolicy.c:1752)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n238 (arch/x86/include/generated/asm/syscalls_64.h:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2657 (include/linux/mm.h:2657)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2007 (mm/memory.c:2007)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n2041 (mm/memory.c:2041)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n4020 (mm/memory.c:4020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n4037 (mm/memory.c:4037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n4103 (mm/memory.c:4103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n4140 (mm/memory.c:4140)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/shmem.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n3746 (mm/shmem.c:3746)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n342 (fs/open.c:342)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1049 (mm/madvise.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1346 (mm/madvise.c:1346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1669 (mm/madvise.c:1669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1885 (mm/madvise.c:1885)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1978 (mm/madvise.c:1978)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1987 (mm/madvise.c:1987)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1985 (mm/madvise.c:1985)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n1985 (mm/madvise.c:1985)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n29 (arch/x86/include/generated/asm/syscalls_64.h:29)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cec1e6e5d1ab33403b809f79cd20d6aff124ccfe (cec1e6e5d1ab)