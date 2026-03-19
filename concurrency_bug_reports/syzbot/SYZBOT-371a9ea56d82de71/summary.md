# SYZBOT-371a9ea56d82de71 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_poll / tcp_recvmsg (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=371a9ea56d82de713b84d961c424b455addf3a90
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7db48e983930285b765743ebd665aecf9850582b (tcp: annotate tp->copied_seq lockless reads)