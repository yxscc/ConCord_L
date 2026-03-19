# SYZBOT-fa43f1b63e3aa6f6 - Syzbot Bug Report

## Title
KCSAN: data-race in __delete_from_swap_cache / __try_to_reclaim_swap

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=fa43f1b63e3aa6f66329
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=818f916e3a07bf0c64bbf5e250ad209eebe21c85 (mm: swap: prevent possible data-race in __try_to_reclaim_swap)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n163 (mm/swap_state.c:163)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n243 (mm/swap_state.c:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swapfile.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1850 (mm/swapfile.c:1850)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n293 (mm/swap_state.c:293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swap_state.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n325 (mm/swap_state.c:325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n136 (mm/mmu_gather.c:136)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n149 (mm/mmu_gather.c:149)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n366 (mm/mmu_gather.c:366)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmu_gather.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n373 (mm/mmu_gather.c:373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1700 (mm/memory.c:1700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1739 (mm/memory.c:1739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1768 (mm/memory.c:1768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1789 (mm/memory.c:1789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1810 (mm/memory.c:1810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1856 (mm/memory.c:1856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1900 (mm/memory.c:1900)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1864 (mm/mmap.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1347 (kernel/fork.c:1347)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1369 (kernel/fork.c:1369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n571 (kernel/exit.c:571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n926 (kernel/exit.c:926)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1088 (kernel/exit.c:1088)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n2917 (kernel/signal.c:2917)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n328 (include/linux/entry-common.h:328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swapfile.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n198 (mm/swapfile.c:198)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/swapfile.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1915 (mm/swapfile.c:1915)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1656 (mm/memory.c:1656)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1739 (mm/memory.c:1739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1768 (mm/memory.c:1768)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1789 (mm/memory.c:1789)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1810 (mm/memory.c:1810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1856 (mm/memory.c:1856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1900 (mm/memory.c:1900)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1864 (mm/mmap.c:1864)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1347 (kernel/fork.c:1347)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/fork.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1369 (kernel/fork.c:1369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n571 (kernel/exit.c:571)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n926 (kernel/exit.c:926)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1055 (kernel/exit.c:1055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1053 (kernel/exit.c:1053)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n1053 (kernel/exit.c:1053)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n61 (arch/x86/include/generated/asm/syscalls_64.h:61)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e32cde8d2bd7d251a8f9b434143977ddf13dcec6 (e32cde8d2bd7)