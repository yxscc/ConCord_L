# SYZBOT-aa5bebed695edacc - Syzbot Bug Report

## Title
KCSAN: data-race in flush_tlb_batched_pending / try_to_unmap_one

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=aa5bebed695edaccf0df
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5ee2fa2f063649570c702164f47a558a3432dd9e (mm/rmap: fix potential batched TLB flush race)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n691 (mm/rmap.c:691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n594 (mm/madvise.c:594)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n128 (mm/pagewalk.c:128)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n205 (mm/pagewalk.c:205)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n240 (mm/pagewalk.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n277 (mm/pagewalk.c:277)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n379 (mm/pagewalk.c:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/pagewalk.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n475 (mm/pagewalk.c:475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n734 (mm/madvise.c:734)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n822 (mm/madvise.c:822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n996 (mm/madvise.c:996)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1202 (mm/madvise.c:1202)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1228 (mm/madvise.c:1228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1226 (mm/madvise.c:1226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/madvise.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1226 (mm/madvise.c:1226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n636 (mm/rmap.c:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1515 (mm/rmap.c:1515)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n2301 (mm/rmap.c:2301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n1760 (mm/vmscan.c:1760)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n2435 (mm/vmscan.c:2435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n2662 (mm/vmscan.c:2662)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n2981 (mm/vmscan.c:2981)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n3170 (mm/vmscan.c:3170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n3293 (mm/vmscan.c:3293)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n4069 (mm/vmscan.c:4069)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n4260 (mm/vmscan.c:4260)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/vmscan.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n4520 (mm/vmscan.c:4520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8#n327 (kernel/kthread.c:327)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6f38be8f2ccd9babf04b9b23539108542a59fcb8 (6f38be8f2ccd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=42eb8fdac2fc5d62392dcfcf0253753e821a97b0 (42eb8fdac2fc)