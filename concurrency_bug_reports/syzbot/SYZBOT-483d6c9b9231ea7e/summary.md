# SYZBOT-483d6c9b9231ea7e - Syzbot Bug Report

## Title
KCSAN: data-race in p9_conn_cancel / p9_poll_workfn (9)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=483d6c9b9231ea7e1851
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fbc0283fbeae27b88448c90305e738991457fee2 (9p/trans_fd: mark concurrent read and writes to p9_conn->err)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n199 (net/9p/trans_fd.c:199)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n522 (net/9p/trans_fd.c:522)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3319 (kernel/workqueue.c:3319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3400 (kernel/workqueue.c:3400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n625 (net/9p/trans_fd.c:625)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/9p/trans_fd.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n1177 (net/9p/trans_fd.c:1177)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3238 (kernel/workqueue.c:3238)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3319 (kernel/workqueue.c:3319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n3400 (kernel/workqueue.c:3400)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=4701f33a10702d5fc577c32434eb62adde0a1ae1#n244 (arch/x86/entry/entry_64.S:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4701f33a10702d5fc577c32434eb62adde0a1ae1 (4701f33a1070)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bb066fe812d6fb3a9d01c073d9f1e2fd5a63403b (bb066fe812d6)