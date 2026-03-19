# SYZBOT-4a03518df1e31b53 - Syzbot Bug Report

## Title
KCSAN: data-race in __es_find_extent_range / __es_find_extent_range (6)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4a03518df1e31b537066
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=492888df0c7b42fc0843631168b0021bc4caee84 (ext4: fix data races when using cached status extents)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n296 (fs/ext4/extents_status.c:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n318 (fs/ext4/extents_status.c:318)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n2284 (fs/ext4/extents.c:2284)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n4191 (fs/ext4/extents.c:4191)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n576 (fs/ext4/inode.c:576)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/readpage.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n300 (fs/ext4/readpage.c:300)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n3308 (fs/ext4/inode.c:3308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n2424 (mm/filemap.c:2424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n3367 (mm/filemap.c:3367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n4155 (mm/memory.c:4155)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n4506 (mm/memory.c:4506)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n4635 (mm/memory.c:4635)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n4923 (mm/memory.c:4923)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n5065 (mm/memory.c:5065)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/memory.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n5211 (mm/memory.c:5211)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n925 (mm/gup.c:925)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1147 (mm/gup.c:1147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1543 (mm/gup.c:1543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1652 (mm/gup.c:1652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/mm.h?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n3026 (include/linux/mm.h:3026)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/util.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n547 (mm/util.c:547)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mmap.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1410 (mm/mmap.c:1410)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n270 (fs/ext4/extents_status.c:270)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n345 (fs/ext4/extents_status.c:345)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n399 (fs/ext4/extents_status.c:399)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/extents_status.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n415 (fs/ext4/extents_status.c:415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1694 (fs/ext4/inode.c:1694)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1806 (fs/ext4/inode.c:1806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1870 (fs/ext4/inode.c:1870)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n2034 (fs/buffer.c:2034)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n2084 (fs/buffer.c:2084)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/inode.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n3084 (fs/ext4/inode.c:3084)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n3926 (mm/filemap.c:3926)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n289 (fs/ext4/file.c:289)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n1851 (include/linux/fs.h:1851)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n491 (fs/read_write.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n584 (fs/read_write.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n637 (fs/read_write.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n649 (fs/read_write.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n646 (fs/read_write.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=44149752e9987a9eac5ad78e6d3a20934b5e018d#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=44149752e9987a9eac5ad78e6d3a20934b5e018d (44149752e998)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8ca09d5fa3549d142c2080a72a4c70ce389163cd (8ca09d5fa354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2eb29d59ddf02e39774abfb60b2030b0b7e27c1f (2eb29d59ddf0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=47e9aa14ce5abca70d6584a8d8213707d197c38e (47e9aa14ce5a)