# SYZBOT-c3dbc239259940ed - Syzbot Bug Report

## Title
KCSAN: data-race in snd_seq_fifo_cell_out / snd_seq_fifo_poll_wait

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c3dbc239259940ededba
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1f9fc89cbbe8a7a8648ea2f827f7d8590e62e52c (ALSA: seq: Fix KCSAN data-race warning at snd_seq_fifo_poll_wait())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_fifo.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n153 (sound/core/seq/seq_fifo.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_fifo.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n173 (sound/core/seq/seq_fifo.c:173)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_clientmgr.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n478 (sound/core/seq/seq_clientmgr.c:478)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n830 (io_uring/rw.c:830)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n941 (io_uring/rw.c:941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1020 (io_uring/rw.c:1020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1773 (io_uring/io_uring.c:1773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1796 (io_uring/io_uring.c:1796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1908 (io_uring/io_uring.c:1908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io-wq.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n642 (io_uring/io-wq.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io-wq.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n696 (io_uring/io-wq.c:696)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_fifo.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n216 (sound/core/seq/seq_fifo.c:216)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/sound/core/seq/seq_clientmgr.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1160 (sound/core/seq/seq_clientmgr.c:1160)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/poll.h?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n82 (include/linux/poll.h:82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n46 (io_uring/rw.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n927 (io_uring/rw.c:927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1020 (io_uring/rw.c:1020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1773 (io_uring/io_uring.c:1773)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1796 (io_uring/io_uring.c:1796)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n2025 (io_uring/io_uring.c:2025)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1415 (io_uring/io_uring.c:1415)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1102 (io_uring/io_uring.c:1102)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1167 (io_uring/io_uring.c:1167)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n1185 (io_uring/io_uring.c:1185)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n227 (kernel/task_work.c:227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n2807 (kernel/signal.c:2807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n40 (kernel/entry/common.c:40)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/irq-entry-common.h?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n225 (include/linux/irq-entry-common.h:225)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n175 (include/linux/entry-common.h:175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n210 (include/linux/entry-common.h:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585#n100 (arch/x86/entry/syscall_64.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)