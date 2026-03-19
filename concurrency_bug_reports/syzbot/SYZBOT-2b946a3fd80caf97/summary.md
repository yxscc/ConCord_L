# SYZBOT-2b946a3fd80caf97 - Syzbot Bug Report

## Title
KCSAN: data-race in io_sq_thread / io_sq_thread_park (9)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2b946a3fd80caf971b21
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=e4956dc7a84da074fd8dc10f7abd147f15b3ae58 (io_uring/sqpoll: annotate debug task == current with data_race())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/sqpoll.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n383 (io_uring/sqpoll.c:383)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/sqpoll.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n47 (io_uring/sqpoll.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n2786 (io_uring/io_uring.c:2786)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n3231 (kernel/workqueue.c:3231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n3312 (kernel/workqueue.c:3312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n3390 (kernel/workqueue.c:3390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n389 (kernel/kthread.c:389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n147 (arch/x86/kernel/process.c:147)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=6a0e38264012809afa24113ee2162dc07f4ed22b#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6a0e38264012809afa24113ee2162dc07f4ed22b (6a0e38264012)