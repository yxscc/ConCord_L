# SYZBOT-d69a7cc8c683c2cb - Syzbot Bug Report

## Title
KCSAN: data-race in p9_conn_cancel / p9_write_work (7)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d69a7cc8c683c2cb7506
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fbc0283fbeae27b88448c90305e738991457fee2 (9p/trans_fd: mark concurrent read and writes to p9_conn->err)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n199 (net/9p/trans_fd.c:199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n406 (net/9p/trans_fd.c:406)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3319 (kernel/workqueue.c:3319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3400 (kernel/workqueue.c:3400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n453 (net/9p/trans_fd.c:453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3319 (kernel/workqueue.c:3319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n3400 (kernel/workqueue.c:3400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=21e4543a2e2f8538373d1d19264c4bae6f13e798#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=21e4543a2e2f8538373d1d19264c4bae6f13e798 (21e4543a2e2f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=febbc555cf0fff895546ddb8ba2c9a523692fb55 (febbc555cf0f)