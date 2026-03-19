# SYZBOT-123b88b9ddea8e98 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_add_backlog / tcp_grow_window.isra.0

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=123b88b9ddea8e98670ba5ecd2204dfa1f87d3cc
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=70c2655849a25431f31b505a07fe0c861e5e41fb (net-backports: net: silence KCSAN warnings about sk->sk_backlog.len reads)