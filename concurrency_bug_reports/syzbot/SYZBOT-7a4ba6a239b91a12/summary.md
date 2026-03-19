# SYZBOT-7a4ba6a239b91a12 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in ext4_superblock_csum_set

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7a4ba6a239b91a126c28
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d196e229a80c39254f4adbc312f55f5198e98941 (Revert "ext4: fix superblock checksum calculation race")
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/buffer_head.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n364 (include/linux/buffer_head.h:364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1648 (include/linux/fs.h:1648)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n354 (fs/namespace.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n774 (include/linux/fs.h:774)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n62 (fs/open.c:62)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n5417 (fs/ext4/inode.c:5417)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n4248 (fs/ext4/inode.c:4248)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/spinlock.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n364 (include/linux/spinlock.h:364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/ext4.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n3314 (fs/ext4/ext4.h:3314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/core.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n7298 (kernel/sched/core.c:7298)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/buffer_head.h?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n364 (include/linux/buffer_head.h:364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n301 (fs/ext4/super.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n5536 (fs/ext4/super.c:5536)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/super.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1017 (fs/ext4/super.c:1017)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/mballoc.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1506 (fs/ext4/mballoc.c:1506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/mballoc.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n4177 (fs/ext4/mballoc.c:4177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/mballoc.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n4441 (fs/ext4/mballoc.c:4441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n4250 (fs/ext4/inode.c:4250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n5492 (fs/ext4/inode.c:5492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/attr.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n336 (fs/attr.c:336)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n64 (fs/open.c:64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n2910 (fs/namei.c:2910)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n3256 (fs/namei.c:3256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n3369 (fs/namei.c:3369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n3396 (fs/namei.c:3396)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1168 (fs/open.c:1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1184 (fs/open.c:1184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1258 (fs/open.c:1258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1252 (fs/open.c:1252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n1252 (fs/open.c:1252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=af6e7de0c7d1338c3e4224c764fbcb7e28064df9 (af6e7de0c7d1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ed8780e3f2ecc82645342d070c6b4e530532e680 (ed8780e3f2ec)