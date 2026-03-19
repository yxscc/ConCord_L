# SYZBOT-1b830cb1f67689d4 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_recv_udp / datagram_poll

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=1b830cb1f67689d40808274aedfcf72ae6e547fd
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3f926af3f4d688e2e11e7f8ed04e277a14d4d4a4 (net: use skb_queue_empty_lockless() in busy poll contexts)