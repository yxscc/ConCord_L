# SYZBOT-6a2a295ae3340e8e - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_sendmsg_locked / tcp_stream_memory_free

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=6a2a295ae3340e8e2284f831e2dc77b36ba6ef91
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=0f31746452e6793ad6271337438af8f4defb8940 (tcp: annotate tp->write_seq lockless reads)