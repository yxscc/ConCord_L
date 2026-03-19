# SYZBOT-99938118dfd9e1b0 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in bio_poll

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=99938118dfd9e1b0741a
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9650b453a3d4b1b8ed4ea8bcb9b40109608d1faf (block: ignore RWF_HIPRI hint for sync dio)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0f38d76646157357fcfa02f50575ea044830c494 (blk-mq: cleanup blk_mq_submit_bio)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n941 (block/blk-core.c:941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n313 (mm/kasan/report.c:313)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n429 (mm/kasan/report.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n491 (mm/kasan/report.c:491)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-core.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n941 (block/blk-core.c:941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/iomap/direct-io.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n658 (fs/iomap/direct-io.c:658)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/iomap/direct-io.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n681 (fs/iomap/direct-io.c:681)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n566 (fs/ext4/file.c:566)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/ext4/file.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n677 (fs/ext4/file.c:677)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n852 (fs/read_write.c:852)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n925 (fs/read_write.c:925)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n1022 (fs/read_write.c:1022)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n2441 (mm/page_alloc.c:2441)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n4182 (mm/page_alloc.c:4182)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n5408 (mm/page_alloc.c:5408)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n1799 (mm/slub.c:1799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n1944 (mm/slub.c:1944)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n2004 (mm/slub.c:2004)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3005 (mm/slub.c:3005)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3092 (mm/slub.c:3092)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3183 (mm/slub.c:3183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3225 (mm/slub.c:3225)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3232 (mm/slub.c:3232)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/slub.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3242 (mm/slub.c:3242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/mempool.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n392 (mm/mempool.c:392)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/bio.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n492 (block/bio.c:492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/bio.h?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n426 (include/linux/bio.h:426)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3025 (fs/buffer.c:3025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/buffer.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3051 (fs/buffer.c:3051)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/jbd2/commit.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n764 (fs/jbd2/commit.c:764)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/jbd2/journal.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n213 (fs/jbd2/journal.c:213)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n376 (kernel/kthread.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/page_owner.h?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n24 (include/linux/page_owner.h:24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n1356 (mm/page_alloc.c:1356)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n1406 (mm/page_alloc.c:1406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3328 (mm/page_alloc.c:3328)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/page_alloc.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n3423 (mm/page_alloc.c:3423)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n2535 (kernel/rcu/tree.c:2535)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/rcu/tree.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n2786 (kernel/rcu/tree.c:2786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a#n558 (kernel/softirq.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a (c5eb0a61238d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a (c5eb0a61238d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a (c5eb0a61238d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4634129ad9fdc89d10b597fc6f8f4336fb61e105 (4634129ad9fd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c5eb0a61238dd6faf37f58c9ce61c9980aaffd7a (c5eb0a61238d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7e57714cd0ad2d5bb90e50b5096a0e671dec1ef3 (7e57714cd0ad)