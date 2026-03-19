# SYZBOT-4b16e156132582a9 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_add_backlog / tcp_recvmsg

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=4b16e156132582a982b9c4a8397aa64599ba6663
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8265792bf8871acc2d00fd03883d830e2249d395 (net-backports: net: silence KCSAN warnings around sk_add_backlog() calls)