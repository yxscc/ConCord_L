# SYZBOT-c584225dabdea2f7 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in ntfs_iget

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c584225dabdea2f71969
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4dfe6bd94959222e18d512bdf15f6bf9edb9c27c (ntfs: check for valid standard information attribute)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f40ddce88593482919761f74910f42f4b84c004b (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=28a17338738839494752c5da3e12c889a55219db (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/inode.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n645 (fs/ntfs/inode.c:645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n385 (mm/kasan/report.c:385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n545 (mm/kasan/report.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n562 (mm/kasan/report.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/inode.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n645 (fs/ntfs/inode.c:645)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/inode.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n177 (fs/ntfs/inode.c:177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/super.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n1589 (fs/ntfs/super.c:1589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/super.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n1817 (fs/ntfs/super.c:1817)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ntfs/super.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n2893 (fs/ntfs/super.c:2893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n1419 (fs/super.c:1419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_context.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n592 (fs/fs_context.c:592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n1549 (fs/super.c:1549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n2875 (fs/namespace.c:2875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n3205 (fs/namespace.c:3205)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n3218 (fs/namespace.c:3218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n3426 (fs/namespace.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n3403 (fs/namespace.c:3403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n3403 (fs/namespace.c:3403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=418baf2c28f3473039f2f7377760bd8f6897ae18#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=418baf2c28f3473039f2f7377760bd8f6897ae18 (418baf2c28f3)