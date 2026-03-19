# SYZBOT-5f188c38f1541db5 - Syzbot Bug Report

## Title
KCSAN: data-race in __tcp_select_window / tcp_add_backlog

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=5f188c38f1541db5b44a106574af446acad93dfa
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=70c2655849a25431f31b505a07fe0c861e5e41fb (net: silence KCSAN warnings about sk->sk_backlog.len reads)