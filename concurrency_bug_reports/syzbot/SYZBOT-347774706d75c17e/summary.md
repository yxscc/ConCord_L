# SYZBOT-347774706d75c17e - Syzbot Bug Report

## Title
KCSAN: data-race in __dev_queue_xmit / pfifo_fast_dequeue

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=347774706d75c17ecb273c6aaf9c1910e8e08495
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=90b2be27bb0e56483f335cc10fb59ec66882b949 (net/sched: annotate lockless accesses to qdisc->empty)