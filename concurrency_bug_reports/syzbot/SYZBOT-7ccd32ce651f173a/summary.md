# SYZBOT-7ccd32ce651f173a - Syzbot Bug Report

## Title
KCSAN: data-race in sk_wait_data / tcp_queue_rcv

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=7ccd32ce651f173aeab45533c418120ed03f8dfe
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8cc62ca3e660ae3fdaee533b1d554297cd2ae82 (net: add a READ_ONCE() in skb_peek_tail())