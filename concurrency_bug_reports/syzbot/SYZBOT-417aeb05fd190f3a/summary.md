# SYZBOT-417aeb05fd190f3a - Syzbot Bug Report

## Title
KCSAN: data-race in __unmap_hugepage_range / alloc_surplus_hugetlb_folio

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=417aeb05fd190f3a6da9
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=21cc2b5c5062a256ae9064442d37ebbc23f5aef7 (mm/hugetlb: add missing hugetlb_lock in __unmap_hugepage_range())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/hugetlb.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2272 (mm/hugetlb.c:2272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/hugetlb.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2434 (mm/hugetlb.c:2434)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/hugetlb.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n5317 (mm/hugetlb.c:5317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/hugetlb.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n7328 (mm/hugetlb.c:7328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/hugetlbfs/inode.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n153 (fs/hugetlbfs/inode.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2289 (include/linux/fs.h:2289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/internal.h?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n167 (mm/internal.h:167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2413 (mm/vma.c:2413)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2476 (mm/vma.c:2476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2669 (mm/vma.c:2669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n2739 (mm/vma.c:2739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n558 (mm/mmap.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n580 (mm/util.c:580)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n604 (mm/mmap.c:604)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n10 (arch/x86/include/generated/asm/syscalls_64.h:10)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/hugetlb.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n5954 (mm/hugetlb.c:5954)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1928 (mm/memory.c:1928)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1976 (mm/memory.c:1976)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1228 (mm/vma.c:1228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1277 (mm/vma.c:1277)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1536 (mm/vma.c:1536)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vma.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1584 (mm/vma.c:1584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1335 (mm/mremap.c:1335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1566 (mm/mremap.c:1566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1925 (mm/mremap.c:1925)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1981 (mm/mremap.c:1981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1949 (mm/mremap.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mremap.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n1949 (mm/mremap.c:1949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n26 (arch/x86/include/generated/asm/syscalls_64.h:26)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0cc53520e68bea7fb80fdc6bdf8d226d1b6a98d9 (0cc53520e68b)