# SYZBOT-c2e5712cbb14c95d - Syzbot Bug Report

## Title
KCSAN: data-race in mprotect_fixup / try_to_migrate_one

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c2e5712cbb14c95d4847
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e92b6e7bb6189d688ab8f9b27e3992cd8568ee4b (mm: use READ/WRITE_ONCE() for vma->vm_flags on migrate, mprotect)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n875 (include/linux/mm.h:875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n887 (include/linux/mm.h:887)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mprotect.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n679 (mm/mprotect.c:679)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mprotect.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n840 (mm/mprotect.c:840)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mprotect.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n861 (mm/mprotect.c:861)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mprotect.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n858 (mm/mprotect.c:858)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mprotect.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n858 (mm/mprotect.c:858)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n11 (arch/x86/include/generated/asm/syscalls_64.h:11)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n2321 (mm/rmap.c:2321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/rmap.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n2646 (mm/rmap.c:2646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1320 (mm/migrate.c:1320)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1866 (mm/migrate.c:1866)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1989 (mm/migrate.c:1989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/migrate.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n2098 (mm/migrate.c:2098)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1394 (mm/mempolicy.c:1394)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1537 (mm/mempolicy.c:1537)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1611 (mm/mempolicy.c:1611)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1607 (mm/mempolicy.c:1607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempolicy.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n1607 (mm/mempolicy.c:1607)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n238 (arch/x86/include/generated/asm/syscalls_64.h:238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d009de7d54281f5c23d7d82ec5e6e2d54609791a (d009de7d5428)