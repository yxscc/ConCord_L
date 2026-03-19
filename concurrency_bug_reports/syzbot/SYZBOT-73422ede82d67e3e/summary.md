# SYZBOT-73422ede82d67e3e - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_add_backlog / tcp_recvmsg (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=73422ede82d67e3e7d0a25c0ff0a9ae66d1f3f45
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9ed498c6280a2f2b51d02df96df53037272ede49 (net-backports: net: silence data-races on sk_backlog.tail)