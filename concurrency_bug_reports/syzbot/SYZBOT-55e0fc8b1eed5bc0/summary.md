# SYZBOT-55e0fc8b1eed5bc0 - Syzbot Bug Report

## Title
KCSAN: data-race in tcp_ack / tcp_poll (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=55e0fc8b1eed5bc00a04e9feca83fc60ef301291
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ab4e846a82d0ae00176de19f2db3c5c64f8eb5f2 (tcp: annotate sk->sk_wmem_queued lockless reads)