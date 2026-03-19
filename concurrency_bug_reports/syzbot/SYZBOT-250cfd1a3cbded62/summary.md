# SYZBOT-250cfd1a3cbded62 - Syzbot Bug Report

## Title
KCSAN: data-race in __skb_wait_for_more_packets / __sock_queue_rcv_skb

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=250cfd1a3cbded626989389f2c96ed01bbeb01a0
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c422d0ce97552dde4a97e6290de70ec6efb0fc6 (net: add READ_ONCE() annotation in __skb_wait_for_more_packets())