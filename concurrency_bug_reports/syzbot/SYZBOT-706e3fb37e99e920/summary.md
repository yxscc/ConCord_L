# SYZBOT-706e3fb37e99e920 - Syzbot Bug Report

## Title
KCSAN: data-race in sk_wait_data / skb_queue_tail

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=706e3fb37e99e9209dd14f8a9380d8630c5cb618
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8cc62ca3e660ae3fdaee533b1d554297cd2ae82 (net-backports: net: add a READ_ONCE() in skb_peek_tail())