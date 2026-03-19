# SYZBOT-71d2fc4ece61f7e2 - Syzbot Bug Report

## Title
general protection fault in perf_trace_block_get_rq

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 2
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=71d2fc4ece61f7e21c3706cecf521a3df17d48ff
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8e9ec16611baa8db77a7d46facd2ba7aa525955 (block: tolerate tracing of NULL bio)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/trace/events/block.h?id=1d53d908b79d7870d89063062584eead4cf83448#n384 (include/trace/events/block.h:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/trace/events/block.h?id=1d53d908b79d7870d89063062584eead4cf83448#n423 (include/trace/events/block.h:423)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/block/blk-core.c?id=1d53d908b79d7870d89063062584eead4cf83448#n1283 (block/blk-core.c:1283)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/block/blk-core.c?id=1d53d908b79d7870d89063062584eead4cf83448#n1355 (block/blk-core.c:1355)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/block/blk-core.c?id=1d53d908b79d7870d89063062584eead4cf83448#n1402 (block/blk-core.c:1402)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/block/blk-core.c?id=1d53d908b79d7870d89063062584eead4cf83448#n1427 (block/blk-core.c:1427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/block/scsi_ioctl.c?id=1d53d908b79d7870d89063062584eead4cf83448#n451 (block/scsi_ioctl.c:451)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/scsi/sg.c?id=1d53d908b79d7870d89063062584eead4cf83448#n1070 (drivers/scsi/sg.c:1070)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=1d53d908b79d7870d89063062584eead4cf83448#n45 (fs/ioctl.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=1d53d908b79d7870d89063062584eead4cf83448#n685 (fs/ioctl.c:685)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=1d53d908b79d7870d89063062584eead4cf83448#n700 (fs/ioctl.c:700)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=1d53d908b79d7870d89063062584eead4cf83448#n691 (fs/ioctl.c:691)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/trace/events/block.h?id=1d53d908b79d7870d89063062584eead4cf83448#n384 (include/trace/events/block.h:384)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1d53d908b79d7870d89063062584eead4cf83448 (1d53d908b79d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1d53d908b79d7870d89063062584eead4cf83448 (1d53d908b79d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8dc5b3a6cb2fc5d4f751bda56a378589202a118b (8dc5b3a6cb2f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6f20b7a58cb9c0fe00badcdfd65b1f4a8f28dfc6 (6f20b7a58cb9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1d53d908b79d7870d89063062584eead4cf83448 (1d53d908b79d)