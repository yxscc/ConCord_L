# SYZBOT-2d373c9936c00d7e - Syzbot Bug Report

## Title
KCSAN: data-race in snd_seq_poll / snd_seq_pool_init

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2d373c9936c00d7e120c
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e3cd33ab17c33bd8f1a9df66ec83a15dd8f7afbb (ALSA: seq: Improve data consistency at polling)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_memory.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n469 (sound/core/seq/seq_memory.c:469)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_clientmgr.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1036 (sound/core/seq/seq_clientmgr.c:1036)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n677 (fs/read_write.c:677)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n731 (fs/read_write.c:731)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n742 (fs/read_write.c:742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n739 (fs/read_write.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n739 (fs/read_write.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=fc444ada131001812c5d10b380837238c9cf7c8c#n2 (arch/x86/include/generated/asm/syscalls_64.h:2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_memory.h?id=fc444ada131001812c5d10b380837238c9cf7c8c#n83 (sound/core/seq/seq_memory.h:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_clientmgr.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n95 (sound/core/seq/seq_clientmgr.c:95)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_clientmgr.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1153 (sound/core/seq/seq_clientmgr.c:1153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/poll.h?id=fc444ada131001812c5d10b380837238c9cf7c8c#n82 (include/linux/poll.h:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n46 (io_uring/rw.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1083 (io_uring/rw.c:1083)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1737 (io_uring/io_uring.c:1737)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1947 (io_uring/io_uring.c:1947)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1373 (io_uring/io_uring.c:1373)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1059 (io_uring/io_uring.c:1059)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1123 (io_uring/io_uring.c:1123)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n1141 (io_uring/io_uring.c:1141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n227 (kernel/task_work.c:227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n2809 (kernel/signal.c:2809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=fc444ada131001812c5d10b380837238c9cf7c8c#n329 (include/linux/entry-common.h:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=fc444ada131001812c5d10b380837238c9cf7c8c#n89 (arch/x86/entry/common.c:89)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fc444ada131001812c5d10b380837238c9cf7c8c (fc444ada1310)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cb82ca153949c6204af793de24b18a04236e79fd (cb82ca153949)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=48a5eed9ad584315c30ed35204510536235ce402 (48a5eed9ad58)