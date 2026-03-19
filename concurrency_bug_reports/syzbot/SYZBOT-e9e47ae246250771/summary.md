# SYZBOT-e9e47ae246250771 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_add_backlog / tcp_rcv_space_adjust (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=e9e47ae246250771ffdcc958052b696e80ba6191
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ebb3b78db7bf842270a46fd4fe7cc45c78fa5ed6 (tcp: annotate sk->sk_rcvbuf lockless reads)