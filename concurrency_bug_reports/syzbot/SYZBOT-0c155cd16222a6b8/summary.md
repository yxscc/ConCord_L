# SYZBOT-0c155cd16222a6b8 - Syzbot Bug Report

## Title
KCSAN: data-race in __dev_queue_xmit / net_tx_action

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0c155cd16222a6b8231d7faec3a4ec7577cb9e36
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90b2be27bb0e56483f335cc10fb59ec66882b949 (net/sched: annotate lockless accesses to qdisc->empty)