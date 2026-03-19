# SYZBOT-630679ddf6c0deba - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_add_backlog / tcp_try_rmem_schedule

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=630679ddf6c0debaa18d11dabc952f61efa00e3b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ebb3b78db7bf842270a46fd4fe7cc45c78fa5ed6 (tcp: annotate sk->sk_rcvbuf lockless reads)