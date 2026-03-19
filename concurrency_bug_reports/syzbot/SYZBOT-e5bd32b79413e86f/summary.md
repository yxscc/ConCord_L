# SYZBOT-e5bd32b79413e86f - Syzbot Bug Report

## Title
KCSAN: data-race in pcpu_balance_workfn / pcpu_nr_pages (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e5bd32b79413e86f389e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b112a4e0a1af5745f987a1692553bf02c890babc (mm/percpu: prevent concurrency problem for pcpu_nr_populated read with spin lock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/percpu.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n1540 (mm/percpu.c:1540)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/percpu.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n2152 (mm/percpu.c:2152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/percpu.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n2204 (mm/percpu.c:2204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3321 (kernel/workqueue.c:3321)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3402 (kernel/workqueue.c:3402)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=67a993863163cb88b1b68974c31b0d84ece4293e#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/percpu.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3358 (mm/percpu.c:3358)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/meminfo.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n132 (fs/proc/meminfo.c:132)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/seq_file.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n111 (fs/seq_file.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/seq_file.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n195 (fs/seq_file.c:195)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/proc/inode.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n295 (fs/proc/inode.c:295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n828 (io_uring/rw.c:828)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n941 (io_uring/rw.c:941)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/rw.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n1020 (io_uring/rw.c:1020)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n1738 (io_uring/io_uring.c:1738)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n1761 (io_uring/io_uring.c:1761)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n1968 (io_uring/io_uring.c:1968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n2224 (io_uring/io_uring.c:2224)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n2337 (io_uring/io_uring.c:2337)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3404 (io_uring/io_uring.c:3404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3338 (io_uring/io_uring.c:3338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/io_uring/io_uring.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n3338 (io_uring/io_uring.c:3338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/generated/asm/syscalls_64.h?id=67a993863163cb88b1b68974c31b0d84ece4293e#n427 (arch/x86/include/generated/asm/syscalls_64.h:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n63 (arch/x86/entry/syscall_64.c:63)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/syscall_64.c?id=67a993863163cb88b1b68974c31b0d84ece4293e#n94 (arch/x86/entry/syscall_64.c:94)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=67a993863163cb88b1b68974c31b0d84ece4293e (67a993863163)