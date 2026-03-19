# SYZBOT-903a2ad71fb3f1e4 - Syzbot Bug Report

## Title
KCSAN: data-race in io_req_task_cancel / io_wq_free_work

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=903a2ad71fb3f1e47cf5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=390513642ee6763c7ada07f0a1470474986e6c1c (io_uring: always do atomic put from iowq)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n927 (io_uring/io_uring.c:927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n1360 (io_uring/io_uring.c:1360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n1057 (io_uring/io_uring.c:1057)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n1121 (io_uring/io_uring.c:1121)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n1139 (io_uring/io_uring.c:1139)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n227 (kernel/task_work.c:227)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/signal.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n2809 (kernel/signal.c:2809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/signal.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n337 (arch/x86/kernel/signal.c:337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n111 (kernel/entry/common.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n329 (include/linux/entry-common.h:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n207 (kernel/entry/common.c:207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/entry/common.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n218 (kernel/entry/common.c:218)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n100 (arch/x86/entry/syscall_64.c:100)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/refs.h?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n22 (io_uring/refs.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n1799 (io_uring/io_uring.c:1799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io-wq.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n618 (io_uring/io-wq.c:618)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io-wq.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n669 (io_uring/io-wq.c:669)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n153 (arch/x86/kernel/process.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=92b71befc349587d58fdbbe6cdd68fb67f4933a8 (92b71befc349)