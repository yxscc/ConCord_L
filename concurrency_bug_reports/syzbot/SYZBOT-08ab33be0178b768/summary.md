# SYZBOT-08ab33be0178b768 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in xfs_inobt_init_key_from_rec

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=08ab33be0178b76851c8
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2e050e648ad6c74a2f0a28f645155128be0626ca (xfs: fix inobt magic number check)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_ialloc_btree.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n195 (fs/xfs/libxfs/xfs_ialloc_btree.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n17 (lib/dump_stack.c:17)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n53 (lib/dump_stack.c:53)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_ialloc_btree.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n195 (fs/xfs/libxfs/xfs_ialloc_btree.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_btree.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1858 (fs/xfs/libxfs/xfs_btree.c:1858)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_btree.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1948 (fs/xfs/libxfs/xfs_btree.c:1948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_ialloc.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n75 (fs/xfs/libxfs/xfs_ialloc.c:75)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_ialloc.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n2235 (fs/xfs/libxfs/xfs_ialloc.c:2235)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_ialloc.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n2364 (fs/xfs/libxfs/xfs_ialloc.c:2364)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/libxfs/xfs_inode_buf.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n556 (fs/xfs/libxfs/xfs_inode_buf.c:556)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_icache.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n475 (fs/xfs/xfs_icache.c:475)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_icache.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n626 (fs/xfs/xfs_icache.c:626)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_mount.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n881 (fs/xfs/xfs_mount.c:881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_super.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1703 (fs/xfs/xfs_super.c:1703)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1119 (fs/super.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/xfs/xfs_super.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1770 (fs/xfs/xfs_super.c:1770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1222 (fs/super.c:1222)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1037 (fs/namespace.c:1037)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n2514 (fs/namespace.c:2514)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n2517 (fs/namespace.c:2517)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n2847 (fs/namespace.c:2847)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3063 (fs/namespace.c:3063)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3077 (fs/namespace.c:3077)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3074 (fs/namespace.c:3074)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n552 (mm/kasan/kasan.c:552)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n489 (mm/kasan/kasan.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3542 (mm/slab.c:3542)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n138 (fs/namei.c:138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n209 (fs/namei.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1095 (fs/open.c:1095)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1119 (fs/open.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1114 (fs/open.c:1114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n447 (mm/kasan/kasan.c:447)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n459 (mm/kasan/kasan.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n520 (mm/kasan/kasan.c:520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/kasan.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n527 (mm/kasan/kasan.c:527)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3486 (mm/slab.c:3486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slab.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n3744 (mm/slab.c:3744)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namei.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n258 (fs/namei.c:258)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1110 (fs/open.c:1110)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1119 (fs/open.c:1119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/open.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n1114 (fs/open.c:1114)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=642e7fd23353e22290e3d51719fcb658dc252342#n287 (arch/x86/entry/common.c:287)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=642e7fd23353e22290e3d51719fcb658dc252342 (642e7fd23353)