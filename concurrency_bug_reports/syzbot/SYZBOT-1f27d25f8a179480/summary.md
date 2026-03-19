# SYZBOT-1f27d25f8a179480 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_poll / tcp_queue_rcv

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=1f27d25f8a179480f628db90ec1a68fa6a377dda
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dba7d9b8c739df27ff3a234c81d6c6b23e3986fa (net-backports: tcp: annotate tp->rcv_nxt lockless reads)