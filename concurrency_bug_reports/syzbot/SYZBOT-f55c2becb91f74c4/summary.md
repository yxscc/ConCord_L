# SYZBOT-f55c2becb91f74c4 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_stream_wait_memory / tcp_shifted_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=f55c2becb91f74c41368f6a9cebec82b5a35c0e4
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ab4e846a82d0ae00176de19f2db3c5c64f8eb5f2 (tcp: annotate sk->sk_wmem_queued lockless reads)