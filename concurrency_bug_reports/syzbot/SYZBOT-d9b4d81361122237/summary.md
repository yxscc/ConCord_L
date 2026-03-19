# SYZBOT-d9b4d81361122237 - Syzbot Bug Report

## Title
KCSAN: data-race in __dev_queue_xmit / __dev_queue_xmit

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=d9b4d81361122237492bd02b14c8efc9c64e762b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90b2be27bb0e56483f335cc10fb59ec66882b949 (net/sched: annotate lockless accesses to qdisc->empty)