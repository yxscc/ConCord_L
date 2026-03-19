# SYZBOT-db20d02a7326d6c2 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_wait_for_more_packets / skb_queue_tail

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=db20d02a7326d6c2ad2b61ad43eb4c3013c9cc27
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c422d0ce97552dde4a97e6290de70ec6efb0fc6 (net: add READ_ONCE() annotation in __skb_wait_for_more_packets())