# SYZBOT-291a90a202a1a4a7 - Syzbot Bug Report

## Title
WARNING: bad unlock balance in get_user_pages_unlocked

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=291a90a202a1a4a7b0c1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c7b6a566b98524baea6a244186e665d22b633545 (mm/gup: Mark lock taken only after a successful retake)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2032 (mm/gup.c:2032)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n4633 (kernel/locking/lockdep.c:4633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n4941 (kernel/locking/lockdep.c:4941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1573 (kernel/locking/rwsem.c:1573)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2032 (mm/gup.c:2032)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2735 (mm/gup.c:2735)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2776 (mm/gup.c:2776)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/gup.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2824 (mm/gup.c:2824)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/iov_iter.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1322 (lib/iov_iter.c:1322)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/bio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n989 (block/bio.c:989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/bio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1045 (block/bio.c:1045)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/block_dev.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n387 (fs/block_dev.c:387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/block_dev.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n477 (fs/block_dev.c:477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/filemap.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2276 (mm/filemap.c:2276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/block_dev.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n2053 (fs/block_dev.c:2053)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1901 (include/linux/fs.h:1901)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1543 (fs/aio.c:1543)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1829 (fs/aio.c:1829)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1878 (fs/aio.c:1878)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1937 (fs/aio.c:1937)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1907 (fs/aio.c:1907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1907 (fs/aio.c:1907)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n295 (arch/x86/entry/common.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1435 (kernel/locking/rwsem.c:1435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/rwsem.c?id=bef7b2a7be28638770972ab2709adf11d601c11a#n1574 (kernel/locking/rwsem.c:1574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bef7b2a7be28638770972ab2709adf11d601c11a (bef7b2a7be28)