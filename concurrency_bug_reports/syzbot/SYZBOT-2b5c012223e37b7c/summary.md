# SYZBOT-2b5c012223e37b7c - Syzbot Bug Report

## Title
KASAN: use-after-free Read in reiserfs_fill_super

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: error

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2b5c012223e37b7c2a88
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d24396c5290ba8ab04ba505176874c4e04a2d53c (reiserfs: add check for an invalid ih_entry_count)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d24396c5290ba8ab04ba505176874c4e04a2d53c (reiserfs: add check for an invalid ih_entry_count)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/reiserfs/inode.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1325 (fs/reiserfs/inode.c:1325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/reiserfs/inode.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1574 (fs/reiserfs/inode.c:1574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n385 (mm/kasan/report.c:385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n545 (mm/kasan/report.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n562 (mm/kasan/report.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/reiserfs/inode.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1325 (fs/reiserfs/inode.c:1325)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/reiserfs/inode.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1574 (fs/reiserfs/inode.c:1574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/reiserfs/super.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n2081 (fs/reiserfs/super.c:2081)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1419 (fs/super.c:1419)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/fs_context.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n592 (fs/fs_context.c:592)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n1549 (fs/super.c:1549)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n2875 (fs/namespace.c:2875)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n3205 (fs/namespace.c:3205)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n3218 (fs/namespace.c:3218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n3426 (fs/namespace.c:3426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n3403 (fs/namespace.c:3403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n3403 (fs/namespace.c:3403)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b3298500b23f0b53a8d81e0d5ad98a29db71f4f0 (b3298500b23f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=34816d20f173a90389c8a7e641166d8ea9dce70a (34816d20f173)